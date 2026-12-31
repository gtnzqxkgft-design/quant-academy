## Douze colis, un camion {#S1}

:::presentation
Un camion, douze clients, une journée. Dans quel ordre passer ? Ce chapitre construit une tournée à la main, l'améliore, puis vérifie qu'elle tient dans le temps et dans le camion. Il compare ensuite la route, le rail et la mer pour un même envoi. Tous les nombres sont inventés.
:::

:::objectifs
- Construire une tournée au plus proche et la mesurer, retour compris.
- L'améliorer en regardant les longs trajets et les croisements.
- Vérifier la place, les heures de livraison et le temps du chauffeur.
- Comparer route, rail et mer sur le coût total, le délai et les émissions.
:::

## Une boucle, pas une liste {#S2}

:::definition id=def-tournee titre="Tournée"
Une boucle qui part du dépôt, passe chez chaque client et revient au dépôt. Avec 12 clients, elle compte 13 trajets.
:::

:::methode titre="Construire au plus proche"
1. Placer le dépôt et les clients sur une carte.
2. Aller du dépôt au client le plus proche.
3. Continuer vers le plus proche pas encore livré.
4. Rentrer au dépôt, puis additionner les km.
:::

:::exemple titre="Douze clients, première version"
Les rues forment un quadrillage. Les positions se lisent (km vers l'est ; km vers le nord), et le dépôt est en (0 ; 0). Clients : A (2 ; 0), B (3 ; 1), C (4 ; 2), D (7 ; 2), E (9 ; 3), F (10 ; 5), G (8 ; 6), H (6 ; 5), I (4 ; 4), J (3 ; 4), K (2 ; 3), L (1 ; 2). Que donne la règle du plus proche ?

--- solution ---

L'ordre est A, B, C, I, J, K, L, D, E, F, G, H. Les trajets font $2 + 2 + 2 + 2 + 1 + 2 + 2 + 6 + 3 + 3 + 3 + 3 + 11 = 42$ km. Après C, le camion part vers I, qui est le plus proche. Il revient alors vers le dépôt et doit repartir loin vers l'est.
:::

:::point id=P1 type=nombre reponse="19" unite="km"
Dépôt–A : 3 km. A–B : 6 km. B–C : 2 km. C–dépôt : 8 km. Combien de km fait la boucle ?
:::

## Gagner des kilomètres {#S3}

:::exemple titre="Les mêmes douze clients, en mieux"
Les deux trajets les plus longs font 6 km (de L à D) et 11 km (de H au dépôt). Comment les éviter ?

--- solution ---

On livre l'est avant de revenir par le centre : A, B, C, D, E, F, G, H, I, J, K, L. Les trajets font $2 + 2 + 2 + 3 + 3 + 3 + 3 + 3 + 3 + 1 + 2 + 2 + 3 = 32$ km, soit 10 km de moins. Ici, on ne peut pas descendre plus bas : F est à 10 km vers l'est, G à 6 km vers le nord, et il faut en revenir, donc rouler au moins $2 \times (10 + 6) = 32$ km.
:::

:::propriete id=prop-detour titre="Prix d'un détour"
Livrer un client X entre A et B ajoute : distance de A à X, plus distance de X à B, moins distance de A à B.
:::

:::methode titre="Améliorer une tournée"
1. Repérer les trajets très longs et les croisements.
2. Déplacer un client, ou inverser une partie de l'ordre.
3. Mesurer. Garder le changement s'il fait gagner, sinon revenir en arrière.
4. Montrer le plan au chauffeur : il connaît les rues, les quais et les interdictions.
:::

:::attention
Quelques essais sans gain ne prouvent pas que la tournée est la plus courte. Douze clients se rangent de plus de 479 millions de façons.
:::

:::point id=P2 type=nombre reponse="5" unite="km"
De A à B : 10 km. Un nouveau client est à 7 km de A et à 8 km de B. Combien de km en plus si on le livre entre les deux ?
:::

## Tenir dans la journée {#S4}

:::definition id=def-fenetre titre="Fenêtre de livraison"
Les heures pendant lesquelles un client accepte de recevoir. Trop tôt, le camion attend. Trop tard, il doit revenir.
:::

:::propriete id=prop-duree titre="Durée d'une tournée"
Durée = temps de route + temps des arrêts + attentes. La pause du chauffeur s'ajoute, et on l'écrit dans le plan dès le début.
:::

:::exemple titre="Des clients entiers"
Douze clients attendent 5 palettes chacun, et un camion en porte 18. Combien de camions, si chaque client est livré en une fois ?

--- solution ---

Trois clients remplissent 15 places, un quatrième n'entre plus. Il faut $12 \div 3 = 4$ camions.
:::

:::attention
Le temps de conduite des camions est réglementé. Avant de bâtir un vrai plan, lis le texte officiel en vigueur : il dépend du véhicule et du trajet. Un plan qui ne tient qu'en roulant plus vite ou en sautant une pause est à refaire.
:::

:::point id=P3 type=nombre reponse="4.5" unite="heures"
Une tournée compte 90 minutes de route et 10 arrêts de 18 minutes. Combien d'heures dure-t-elle ?
:::

## Route, rail ou mer {#S5}

:::definition id=def-porte titre="Coût de porte à porte"
Le transport principal, les camions aux deux bouts, et le coût des jours de voyage. C'est ce total que l'on compare.
:::

:::exemple titre="Un envoi, trois modes"
Un jour de voyage coûte 100 € d'argent immobilisé. Route : 4 000 €, 5 jours. Rail : 3 000 €, 12 jours. Mer : 1 800 €, 35 jours. Les camions des deux bouts sont compris. Quel mode coûte le moins ?

--- solution ---

Route : $4\,000 + 500 = 4\,500$ €. Rail : $3\,000 + 1\,200 = 4\,200$ €. Mer : $1\,800 + 3\,500 = 5\,300$ €. Le rail coûte le moins. Avec une marchandise dix fois moins chère, le jour coûte 10 € et la mer passe devant, à 2 150 €.
:::

:::propriete id=prop-emissions titre="Émissions d'un envoi"
Émissions = grammes de CO2 par tonne et par km × tonnes × km. On divise par 1 000 pour obtenir des kilos. Le facteur dépend du mode et du véhicule : on le prend dans une source publiée.
:::

:::methode titre="Comparer des modes"
1. Éliminer ce qui est impossible : délai, accès, poids.
2. Calculer le coût de porte à porte, jours compris.
3. Regarder les retards possibles, et le stock d'avance qu'ils demandent.
4. Calculer les émissions, puis dire ce que coûte leur baisse.
:::

:::point id=P4 type=nombre reponse="2900" unite="€"
Un transport coûte 2 000 € et dure 15 jours. Un jour de voyage coûte 60 €. Quel est le coût total ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Le carburant augmente. Que faites-vous de vos tournées ? »"
On part d'une mesure, puis on propose un essai.

--- solution ---

« Je mesure d'abord les km et la durée de chaque tournée, retour compris. Je prends la plus longue, je cherche ses longs trajets et ses croisements, et je refais l'ordre avec le chauffeur. On l'essaie deux semaines, puis on compare les km et les livraisons à l'heure. » L'exemple est fictif.
:::

## Récapitulatif {#S7}

:::resume
- Une tournée est une boucle : le retour compte.
- Aller au plus proche donne une première version, à améliorer.
- Cherche les longs trajets et les croisements.
- Respecte la place, les heures du client et le temps du chauffeur.
- Compare route, rail et mer de porte à porte, jours compris.
:::

:::references
- [mit-esd-260j] couvre : le transport, les stocks et les contrats, vus par un responsable. En anglais.
- [openclassrooms-supply-chain] couvre : les stocks, l'approvisionnement et le transport. En français.
- [inrs-logistique] couvre : les risques du secteur et les mesures de prévention. En français.
:::
