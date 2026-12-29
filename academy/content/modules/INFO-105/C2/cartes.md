## Le jour où tout s'est décalé {#S1}

:::mission ref=K01 kp=INFO-105.C2:aligner retour=S6 figure=calendriers titre="Deux colonnes bien rangées"
Même longueur, aucun trou, aucun message.
--- apres ---
On rapproche deux séries par leurs **dates**, jamais par leurs places. Un seul jour férié différent décale tout le reste.
:::

:::predire ref=K02 kp=INFO-105.C2:frequence titre="Un paquet par mois"
Quatre jours, à cheval sur deux mois.
--- apres ---
`resample` regroupe par période. Il faut ensuite dire quoi garder de chaque paquet.
:::

## Changer de rythme {#S2}

:::classer ref=K03 kp=INFO-105.C2:frequence titre="Du jour au mois"
Un prix, des échanges, un nombre de jours.
:::

:::carte ref=K04 kp=INFO-105.C2:frequence lire=def-resample titre="Le total du mois"
Le rythme, puis le geste.
:::

:::carte ref=K07/1 kp=INFO-105.C2:frequence titre="Combien de clôtures ?"
Un marché ne travaille pas tous les jours.
:::

:::piege ref=K06 kp=INFO-105.C2:frequence confiance=oui titre="Remplir les week-ends"
Une ligne par jour, c'est plus joli.
--- apres ---
Ajouter des jours sans marché invente du calme. On garde les jours de Bourse.
:::

:::recap refs=P1,K05/1,K13 kp=INFO-105.C2:frequence titre="D'un rythme à l'autre"
:::

## Une fenêtre qui glisse {#S3}

:::predire ref=K08 kp=INFO-105.C2:fenetre figure=fenetre titre="Le plus haut de deux jours"
La fenêtre avance d'un jour à la fois.
--- apres ---
Une fenêtre glissante donne un nombre par jour, dès qu'elle est pleine.
:::

:::classer ref=K09 kp=INFO-105.C2:fenetre titre="Courte ou longue ?"
5, 60 ou 250 jours.
:::

:::exemple ref=K12/1 kp=INFO-105.C2:fenetre pourquoi_apres=1 titre="Ce qui sort, ce qui entre"
Une moyenne sur 4 jours vaut 10.
--- etape but="Ce qui sort" ---
Demain, 6 quitte la fenêtre.
--- etape but="Ce qui entre" ---
14 arrive : la somme monte de 8.
--- etape but="La moyenne" ---
$10 + 8 \div 4 = 12$.
:::

:::estompe ref=K10 kp=INFO-105.C2:fenetre montrer=2 titre="Le risque d'aujourd'hui"
**L'idée** : mesurer la dispersion des derniers jours, et recommencer chaque matin.
--- etape but="Les données" ---
Un rendement par jour.
--- etape but="L'année" ---
On multiplie par $\sqrt{252}$ à la fin.
--- etape but="La fenêtre" ---
L'écart type des `n` derniers jours.
:::

:::piege ref=K11 kp=INFO-105.C2:fenetre confiance=oui titre="Combler le début"
Plus aucune case vide.
--- apres ---
Les premières cases vides disent la vérité : la fenêtre n'est pas encore pleine.
:::

:::recap refs=P2,K12/2 kp=INFO-105.C2:fenetre titre="La fenêtre avance"
:::

## Deux calendriers {#S4}

:::predire ref=K14 kp=INFO-105.C2:aligner titre="Le mardi solitaire"
Trois jours à gauche, deux à droite.
--- apres ---
`concat` avec `axis=1` rapproche par étiquette et laisse un trou là où il manque un jour.
:::

:::estompe ref=K15 kp=INFO-105.C2:aligner montrer=2 titre="Les jours communs"
**L'idée** : ne comparer que des jours où les deux marchés ont un prix.
--- etape but="Deux séries" ---
Chaque prix est rangé sous son jour.
--- etape but="Côte à côte" ---
`concat` suit les étiquettes : mardi reçoit un trou.
--- etape but="Les jours communs" ---
La ligne à trou s'en va.
:::

:::classer ref=K16 kp=INFO-105.C2:aligner titre="Trois questions, trois remèdes"
Paris fermé, New York ouvert.
:::

:::piege ref=K17 kp=INFO-105.C2:aligner confiance=oui titre="Dans quel ordre ?"
Calculer puis trier, ou l'inverse ?
--- apres ---
D'abord les prix des jours communs, ensuite les rendements : chaque rendement couvre alors la même durée des deux côtés.
:::

:::recap refs=P3,K18/1 kp=INFO-105.C2:aligner titre="Compter les trous"
:::

## Ce que l'on savait à cette heure {#S5}

:::predire ref=K19 kp=INFO-105.C2:connu titre="La moyenne de mai, le 10 mai"
Un test superbe.
--- apres ---
Une moyenne, un maximum ou une clôture n'existent qu'à la fin de leur période.
:::

:::classer ref=K21 kp=INFO-105.C2:connu titre="Connu quand ?"
Avant, après, ou bien plus tard.
:::

:::carte ref=K20 kp=INFO-105.C2:connu figure=heures lire=def-asof titre="Le dernier prix connu"
Des prix arrivent à des heures irrégulières.
:::

:::carte ref=K23 kp=INFO-105.C2:connu titre="Du fichier à la corrélation"
Cinq gestes, un seul bon ordre.
:::

:::piege ref=K22 kp=INFO-105.C2:connu confiance=oui titre="Tokyo répond à New York"
La Terre tourne.
--- apres ---
La même date n'est pas le même moment. Regarde quel marché était encore ouvert.
:::

:::recap refs=P4,K24/1 kp=INFO-105.C2:connu titre="Un mois plus tard"
:::

## Comme un quant {#S6}

:::carte ref=K25 kp=INFO-105.C2:connu titre="La courbe qui devine"
Dix jours d'avance, à chaque virage.
:::

:::carte ref=K26 kp=INFO-105.C2:fenetre titre="Le calme soudain"
Rien ne s'est passé ce matin.
:::

:::carte ref=K27 kp=INFO-105.C2:frequence titre="Les rendements du mois"
Deux lignes à écrire.
:::

:::carte ref=K28 kp=INFO-105.C2:connu titre="Quinze heures trente"
Il manque une information.
:::

:::recap refs=K29/1,K30/1 kp=INFO-105.C2:aligner titre="Compter avant de calculer"
:::
