## Un seul renfort {#S1}

:::presentation
Un entrepôt reçoit, garde, prépare et expédie. Quand les colis partent en retard, on veut ajouter du monde partout. Ce chapitre apprend à faire mieux avec une feuille : dessiner six étapes, écrire la capacité de chacune, trouver celle qui limite les départs, puis prévoir ce qui se passe un jour de pointe. Les entrepôts et les nombres sont inventés.
:::

:::objectifs
- Dessiner les six étapes d'un entrepôt, avec leurs zones d'attente.
- Écrire les capacités dans une même unité, et le stockage en emplacements.
- Trouver le goulot, et calculer le vrai gain d'un renfort.
- Prévoir la file d'attente d'un jour de pointe, heure par heure.
:::

## Six étapes, d'une porte à l'autre {#S2}

:::definition id=def-etapes titre="Les six étapes"
1. **Réception** : décharger, compter, noter les écarts avec le bon de livraison.
2. **Rangement** : porter la marchandise à sa place.
3. **Stockage** : la garder dans un emplacement, une place qui a une adresse.
4. **Préparation** : prélever les articles d'une commande.
5. **Contrôle** : comparer le colis à la commande.
6. **Chargement** : mettre les colis dans le camion.
:::

:::propriete id=prop-stock titre="Le stock sépare l'entrée de la sortie"
Tant que les articles commandés sont en stock, un arrêt de la réception ne bloque pas les départs. Ceux d'aujourd'hui dépendent surtout de la préparation, du contrôle et du chargement.
:::

:::exemple titre="Combien d'emplacements ?"
Il arrive 32 palettes par jour, et il en repart autant. Chacune reste 10 jours. Combien d'emplacements sont occupés ?

--- solution ---

Les arrivées de 10 jours sont présentes en même temps : $32 \times 10 = 320$ emplacements. Il en faut un peu plus, car les arrivées ne sont pas régulières.
:::

:::point id=P1 type=nombre reponse="5"
Les étapes sont numérotées : 1 réception, 2 rangement, 3 stockage, 4 préparation, 5 contrôle, 6 chargement. Un client reçoit une casserole au lieu d'une poêle : la préparation s'est trompée d'article. Quelle étape devait arrêter cette erreur ?
:::

## Combien par heure ? {#S3}

:::definition id=def-capacite titre="Capacité d'une étape"
La quantité qu'une étape peut faire passer en un temps donné, par exemple 80 colis par heure. Pour une équipe : le nombre de personnes, multiplié par le rythme d'une personne.
:::

:::methode titre="Écrire les capacités par heure dans la même unité"
1. Choisir une unité commune, souvent le colis par heure.
2. Convertir : une palette porte tant de colis, un colis contient tant de lignes.
3. Compter les heures travaillées, sans les pauses.
4. Préférer une mesure sur plusieurs journées à quelques minutes de chronomètre.
:::

:::exemple titre="Une durée devient une capacité"
Emballer un colis prend 6 minutes. Trois personnes emballent en même temps. Combien de colis par heure ?

--- solution ---

Une personne : $60 \div 6 = 10$ colis par heure. Trois personnes : $3 \times 10 = 30$ colis par heure.
:::

:::attention
Un rythme se prévoit avec les pauses et les imprévus. Un objectif calculé sur un sprint se paie en erreurs et en blessures.
:::

:::point id=P2 type=nombre reponse="120" unite="colis"
Cinq personnes chargent chacune 24 colis par heure. Combien de colis l'équipe charge-t-elle en une heure ?
:::

## L'étape qui décide pour les autres {#S4}

:::definition id=def-goulot titre="Goulot"
Dans une suite d'étapes que chaque colis doit traverser, le goulot est celle dont la capacité est la plus petite. Elle fixe le nombre de colis qui peuvent sortir, une fois les piles d'avance épuisées.
:::

:::propriete id=prop-goulot titre="Ce que change un renfort"
Renforcer le goulot augmente les départs, jusqu'à la capacité de l'étape la plus lente ensuite. Renforcer une étape avant lui allonge sa pile. Renforcer une étape après lui la fait attendre davantage.
:::

:::methode titre="Trouver le goulot sur une feuille"
1. Dessiner les six cases, et les zones d'attente entre elles.
2. Écrire un nombre d'emplacements dans la case du stockage, et une capacité par heure, dans la même unité, dans les cinq autres.
3. Comparer la réception et le rangement : la plus petite capacité limite l'entrée.
4. Comparer la préparation, le contrôle et le chargement : la plus petite est le goulot des départs.
5. Aller voir sur place : une pile l'attend-elle ?
6. Après chaque changement, recommencer.
:::

:::exemple titre="Le plan complet d'un entrepôt"
Dessine le plan avant de lire la solution. Une palette porte 40 colis, un colis contient 3 lignes.

- Réception : 5 palettes par heure.
- Rangement : 2 caristes, des conducteurs de chariot formés et autorisés, 15 minutes par palette chacun.
- Stockage : 14 palettes arrivent par jour, autant repartent, chacune reste 20 jours.
- Préparation : 6 personnes, 45 lignes par heure chacune.
- Contrôle : 3 personnes, 40 colis par heure chacune.
- Chargement : 2 palettes par heure.

Quelle étape limite l'entrée ? Et les départs ?

--- solution ---

On convertit d'abord.

- Réception : $5 \times 40 = 200$ colis par heure.
- Rangement : chaque cariste range $60 \div 15 = 4$ palettes par heure, soit $2 \times 4 \times 40 = 320$ colis par heure.
- Stockage : $14 \times 20 = 280$ emplacements occupés.
- Préparation : $6 \times 45 = 270$ lignes, soit $270 \div 3 = 90$ colis par heure.
- Contrôle : $3 \times 40 = 120$ colis par heure.
- Chargement : $2 \times 40 = 80$ colis par heure.

On remplit ensuite le plan.

```text
[1 Réception]    200 colis/h
      |
  (attente au quai)
      |
[2 Rangement]    320 colis/h
      |
[3 Stockage]     280 places
      |
[4 Préparation]   90 colis/h
      |
  (attente)
      |
[5 Contrôle]     120 colis/h
      |
  (attente)
      |
[6 Chargement]    80 colis/h
```

À l'entrée, 200 est plus petit que 320 : la réception est la plus lente. Pour les départs, on compare 90, 120 et 80 : le goulot est le chargement. Le contrôle reçoit 90 colis par heure et les passe tous. La zone avant le chargement grandit donc de $90 - 80 = 10$ colis par heure : c'est là qu'il faut prévoir le plus de place.
:::

:::exemple titre="Un renfort de 40, un gain de 15"
Préparation : 85 colis par heure. Contrôle : 70. Chargement : 95. On ajoute au contrôle une personne qui traite 40 colis par heure. Que gagne-t-on ?

--- solution ---

Le contrôle passe à 110. Le plus petit nombre devient 85, à la préparation. Les départs passent de 70 à 85 : on gagne 15 colis par heure, et non 40.
:::

:::point id=P3 type=nombre reponse="90" unite="colis"
Préparation : 70 colis par heure. Contrôle : 85. Chargement : 45. Rien n'attend au départ. Combien de colis sortent, au mieux, en 2 heures ?
:::

## Le jour où tout arrive {#S5}

:::propriete id=prop-file titre="La file d'attente"
Quand il arrive $a$ commandes par heure et que le goulot en traite $c$, avec $a$ plus grand que $c$, la file grandit de $a - c$ chaque heure. Quand les arrivées passent sous $c$, elle diminue de l'écart, jusqu'à zéro.
:::

:::exemple titre="Une matinée de pointe"
Le goulot traite 60 colis par heure. Il arrive 100 commandes par heure de 9 h à 11 h, puis 40 par heure. Chaque commande fait un colis. Quand la file est-elle vide ?

--- solution ---

À 11 h : $(100 - 60) \times 2 = 80$ colis attendent. Ensuite, la file baisse de $60 - 40 = 20$ par heure. Il faut $80 \div 20 = 4$ heures : elle est vide à 15 h.
:::

:::methode titre="Préparer un jour de pointe"
1. Faire un tableau, une ligne par heure : arrivées, traitées, en attente.
2. Repérer l'heure où la file est la plus longue.
3. Déplacer vers le goulot des personnes déjà formées à ce poste.
4. Annoncer une heure limite de commande que l'on peut tenir.
5. Garder une marge pour une panne ou une absence.
:::

:::attention
La pointe ne suspend aucune règle de sécurité. Conduire un chariot élévateur demande une formation et une autorisation de l'employeur, ce jour-là comme les autres.
:::

:::point id=P4 type=nombre reponse="70" unite="commandes"
Il arrive 100 commandes par heure pendant 2 heures. Le goulot en traite 65 par heure. Rien n'attendait au début. Combien attendent à la fin ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Nos colis partent en retard. Que faites-vous le premier jour ? »"
On attend une méthode, puis une décision que l'on peut vérifier.

--- solution ---

« Je suis un colis de la réception au chargement et je note où il attend. Je dessine les six étapes, avec les emplacements du stockage et la capacité des cinq autres en colis par heure. Je cherche la plus petite parmi celles des départs. Si c'est le contrôle, j'y déplace une personne déjà formée, puis je mesure les départs pendant quelques jours. Je regarde ensuite quelle étape limite à son tour. » L'exemple est fictif.
:::

:::attention
Avant de postuler, lis les conditions : ces postes demandent souvent des horaires décalés, et parfois le permis de conduire.
:::

## Récapitulatif {#S7}

:::resume
- Réception, rangement, stockage, préparation, contrôle, chargement.
- Le stockage se compte en places, les autres étapes en quantité par heure.
- On compare dans la même unité.
- Le goulot fixe les départs, et il se déplace quand on le renforce.
- Une file grandit de ce qui arrive, moins ce qui passe.
- Un total de journée peut cacher une heure de pointe.
:::

:::references
- [warehouse-science] couvre : un manuel libre sur l'organisation des entrepôts. En anglais, version de travail.
- [mit-esd-260j] couvre : stocks et transport, vus par un responsable. En anglais.
- [inrs-logistique] couvre : les risques du secteur et leur prévention. En français.
- [openclassrooms-supply-chain] couvre : une introduction aux stocks, à la demande et au transport. En français.
:::
