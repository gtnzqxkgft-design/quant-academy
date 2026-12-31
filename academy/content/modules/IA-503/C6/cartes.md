## Des semaines sans dormir {#S1}

:::mission ref=K01 kp=IA-503.C6:pannes retour=S4 titre="Cinquante-quatre jours"
Un très grand entraînement tourne jour et nuit. Tu regardes le journal des arrêts.
--- apres ---
**S'arrêter n'est pas rater.** Huit arrêts par jour, et plus de 90 % de temps utile : tout tient à la façon de repérer un problème, de sauver, puis de repartir.
:::

:::predire ref=K02 kp=IA-503.C6:courbes titre="Deux courbes qui se quittent"
L'une descend. L'autre remonte.
--- apres ---
**Il faut toujours deux courbes.** La première dit ce qu'il retient. La seconde dit ce qu'il saura faire.
:::

## Quatre formes à reconnaître {#S2}

:::carte ref=K03 kp=IA-503.C6:courbes lire=prop-depart titre="La toute première valeur"
Le modèle ne sait rien encore. On peut pourtant prévoir sa perte.
:::

:::exemple ref=K04/3 kp=IA-503.C6:courbes pourquoi_apres=1 titre="La vitesse de descente"
La perte passe de 3,2 à 2,9 en 10 000 étapes.
--- etape but="La baisse totale" ---
$3{,}2 - 2{,}9 = 0{,}3$.
--- etape but="Par millier d'étapes" ---
$0{,}3 / 10 = 0{,}03$. Ce nombre permet de comparer deux moments de la même courbe : la descente ralentit presque toujours.
:::

:::classer ref=K05 kp=IA-503.C6:courbes titre="Quatre courbes, quatre gestes"
Une forme, une décision. Commence par regarder combien de temps cela dure.
:::

:::carte ref=K06 kp=IA-503.C6:courbes titre="Savoir s'arrêter"
Un record, puis une attente.
:::

:::carte ref=K07 kp=IA-503.C6:courbes titre="Le plateau"
Rien ne bouge. Puis un seul réglage change.
:::

:::piege ref=K08 kp=IA-503.C6:courbes confiance=oui titre="« Elle baisse toujours »"
Il projette une courbe, une seule.
--- apres ---
Pourquoi est-ce si tentant ? **Parce que la perte d'entraînement finit presque toujours par baisser.** Elle récompense aussi la mémoire. Demande la seconde courbe, à chaque fois.
:::

:::recap refs=P1,K04/1 kp=IA-503.C6:courbes titre="Les formes"
:::

## Le bruit et la pente {#S3}

:::predire ref=K09 kp=IA-503.C6:bruit titre="Un point plus haut"
Deux étapes, deux lots de textes.
--- apres ---
**Une perte est mesurée sur un petit lot.** Un lot de poèmes et un lot de recettes ne donnent pas le même nombre. On regarde donc une moyenne.
:::

:::exemple ref=K10/3 kp=IA-503.C6:bruit pourquoi_apres=1 titre="Une moyenne qui avance"
Moyenne 2, mesure 6, poids de l'ancienne : 0,95.
--- etape but="Les poids" ---
0,95 pour la moyenne, 0,05 pour la mesure.
--- etape but="La nouvelle moyenne" ---
$0{,}95 \times 2 + 0{,}05 \times 6 = 2{,}2$. Un pic trois fois plus haut que d'habitude, et la courbe lissée bouge à peine.
:::

:::carte ref=K11 kp=IA-503.C6:bruit titre="Le lissage, en code"
Une seule ligne fait tout le travail.
:::

:::carte ref=K12 kp=IA-503.C6:bruit lire=prop-bruit titre="Seize mesures valent mieux qu'une"
De combien, exactement ?
:::

:::estompe ref=K13 kp=IA-503.C6:bruit montrer=0 titre="Une petite pente"
**L'idée** : comparer une baisse au bruit de ce qui la mesure.
--- etape but="Le nombre de mesures" ---
Des étapes, divisées par un intervalle.
--- etape but="Le bruit d'une moyenne" ---
Une racine au dénominateur.
--- etape but="Le bruit d'une différence" ---
Deux moyennes bruitées, un seul écart.
--- etape but="La conclusion" ---
Combien de fois le bruit ?
:::

:::piege ref=K14 kp=IA-503.C6:bruit confiance=oui titre="« Aucun pic »"
Une courbe lisse, sur une belle diapositive.
--- apres ---
Comment garder les deux ? **La courbe lissée en trait fort, la brute en trait pâle derrière.** On voit la tendance, et ce qu'elle cache.
:::

:::recap refs=P2,K10/1 kp=IA-503.C6:bruit titre="Le bruit"
:::

## Dix mille machines {#S4}

:::predire ref=K15 kp=IA-503.C6:pannes titre="Une panne tous les trois ans"
Une machine solide. Dix mille fois.
--- apres ---
**Le temps entre deux pannes se divise par le nombre de machines.** Une machine sûre, répétée dix mille fois, donne un ensemble qui tombe chaque jour.
:::

:::manipuler ref=K16 kp=IA-503.C6:pannes modele=fonction famille=affine m=8 p=0 x=1 x_min=0 x_max=30 x_pas=1 y_min=0 y_max=240 niveau=160 nom_x="jours" nom_y="arrêts" sans=formule,racines masquer=antecedent titre="Compter les arrêts"
Avance jour après jour, jusqu'à la ligne.
--- apres ---
**Le nombre d'arrêts se prévoit bien, leur heure non.** On prépare donc la reprise, au lieu d'espérer une semaine calme.
:::

:::exemple ref=K17/3 kp=IA-503.C6:pannes pourquoi_apres=1 titre="Le temps moyen entre deux pannes"
45 jours, 360 pannes.
--- etape but="Les heures" ---
$45 \times 24 = 1\,080$ heures.
--- etape but="Par panne" ---
$1\,080 / 360 = 3$ heures. C'est une moyenne : deux pannes peuvent se suivre en dix minutes, puis laisser une journée entière.
:::

:::estompe ref=K18 kp=IA-503.C6:pannes montrer=0 titre="Deux rythmes pour un entraînement"
**L'idée** : avant de choisir un nombre, cherche ce qu'il compte.
--- etape but="La durée" ---
Des jours en heures.
--- etape but="Tous les arrêts" ---
La durée, divisée par le total.
--- etape but="Les arrêts imprévus" ---
La même durée, un autre nombre.
--- etape but="Le choix" ---
Lequel fait perdre du travail ?
:::

:::carte ref=K19 kp=IA-503.C6:pannes titre="L'alerte"
Personne ne regarde l'écran à trois heures du matin.
:::

:::piege ref=K20 kp=IA-503.C6:pannes confiance=oui titre="« Aucun message »"
Le tableau des machines est vert partout.
--- apres ---
Combien passent sans bruit ? Chez ByteDance, en trois mois : 38 236 pannes visibles, 5 948 muettes. **Environ une sur sept.** Ces nombres viennent d'un article qui cite l'étude d'origine.
:::

:::recap refs=P3,K17/1 kp=IA-503.C6:pannes titre="Les pannes"
:::

## Quand sauver, d'où repartir {#S5}

:::predire ref=K21 kp=IA-503.C6:sauvegarde titre="Trop, ou trop peu"
Chaque sauvegarde arrête tout, quelques minutes.
--- apres ---
**Deux pertes tirent dans deux sens.** Sauver souvent coûte du temps à chaque fois. Sauver rarement coûte des heures à chaque panne.
:::

:::exemple ref=K22/3 kp=IA-503.C6:sauvegarde pourquoi_apres=1 titre="La règle de Young"
Sauvegarde : 5 min. Panne : toutes les 360 min.
--- etape but="Le produit" ---
$2 \times 5 \times 360 = 3\,600$.
--- etape but="La racine" ---
$\sqrt{3\,600} = 60$ minutes. Cette règle suppose une sauvegarde courte devant le temps entre deux pannes. Ici, 5 contre 360 : cela va.
:::

:::estompe ref=K23 kp=IA-503.C6:sauvegarde montrer=0 titre="Vérifier la règle"
**L'idée** : additionne le temps passé à sauver et le temps passé à refaire.
--- etape but="Sauver" ---
Une durée, sur un intervalle.
--- etape but="Refaire" ---
La moitié d'un intervalle, à chaque panne.
--- etape but="Quatre fois plus rarement" ---
Recommence les deux calculs, puis additionne.
:::

:::carte ref=K24 kp=IA-503.C6:sauvegarde lire=prop-young titre="Laisser chercher"
Le programme essaie. Il ne connaît pas la racine.
:::

:::carte ref=K25 kp=IA-503.C6:sauvegarde titre="D'où repartir ?"
L'explosion se voit. Son début, moins.
:::

:::piege ref=K26 kp=IA-503.C6:sauvegarde confiance=oui titre="« Quatre fois plus souvent »"
Le raisonnement paraît juste.
--- apres ---
Vérifie avec les nombres d'avant : 5 et 360 donnent 60. **Avec 5 et 90, la racine de 900 donne 30.** Quatre fois moins de temps entre deux pannes, un intervalle deux fois plus court.
:::

:::recap refs=P4,K22/1 kp=IA-503.C6:sauvegarde titre="Les sauvegardes"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-503.C6:courbes titre="« C'est bien, 0,9 ? »"
Un nombre, sans rien autour.
--- apres ---
Demande trois choses : **quels textes, quel découpage en jetons, quel modèle de référence.** Le même modèle peut donner deux pertes très différentes sur deux corpus.
:::

:::carte ref=K28 kp=IA-503.C6:bruit titre="« B est meilleur »"
Trois chiffres après la virgule, et un sourire.
:::

:::carte ref=K29 kp=IA-503.C6:pannes titre="« Combien de jours perdus ? »"
Une question rapide, sur un entraînement réel.
:::

:::carte ref=K30 kp=IA-503.C6:sauvegarde titre="« Trois heures du matin »"
Ton téléphone sonne. Tu es seul de garde.
:::

:::recap refs=K10/2,K22/2 kp=IA-503.C6:sauvegarde titre="Avant de partir"
:::
