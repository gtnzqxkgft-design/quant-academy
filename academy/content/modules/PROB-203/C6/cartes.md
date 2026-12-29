## Vingt stratégies sans valeur {#S1}

:::mission ref=K01 kp=PROB-203.C6:essais retour=S3 titre="Vingt stratégies sans valeur"
Aucune ne marche. Tu ne le sais pas encore.
--- apres ---
À force d'essayer, le hasard finit par offrir une belle découverte. Il faut donc compter tous les essais, pas seulement les réussites.
:::

:::predire ref=K02 kp=PROB-203.C6:essais titre="Au moins une"
Le seuil de 5 % protège un test. Et vingt tests ?
--- apres ---
Même sans aucune bonne stratégie, le chercheur a presque deux chances sur trois de crier victoire.
:::

## Compter les fausses alertes {#S2}

:::carte ref=K03/1 kp=PROB-203.C6:essais lire=prop-alertes titre="Le prix de chaque essai"
Chaque test ajoute sa petite part d'erreur.
:::

:::exemple ref=K04/1 kp=PROB-203.C6:essais pourquoi_apres=1 titre="Passer par « aucune »"
Trois tests, sans aucun effet réel.
--- etape but="Tous silencieux" ---
$0{,}95 \times 0{,}95 \times 0{,}95 \approx 0{,}857$.
--- etape but="Au moins une alerte" ---
$1 - 0{,}857 = 0{,}143$.
:::

:::manipuler modele=fonction famille=exponentielle u0=1 taux=-0.05 x=0 x_min=0 x_max=60 x_pas=1 y_min=0 y_max=1.2 niveau=0.1 nom_x="tests" nom_y="aucune alerte" sans=formule masquer=antecedent ref=K05 kp=PROB-203.C6:essais titre="Le silence devient rare"
Ajoute des tests, un par un.
--- apres ---
Dans une grande étude, l'absence de fausse alerte serait elle-même une surprise.
:::

:::piege ref=K06 kp=PROB-203.C6:essais confiance=oui titre="Les bonbons verts"
Une découverte, un chiffre, un gros titre.
--- apres ---
Une valeur p isolée ne se lit pas sans le nombre d'essais.
:::

:::recap refs=P1,K04/2 kp=PROB-203.C6:essais titre="Combien de fausses alertes ?"
:::

## Corriger le seuil {#S3}

:::estompe ref=K08 kp=PROB-203.C6:corriger montrer=0 titre="Cinq tests, un seuil partagé"
**L'idée** : partager le risque de 5 % entre tous les tests.
--- etape but="Sans correction" ---
0,003 ; 0,012 ; 0,021 et 0,045 passent : 4.
--- etape but="Le seuil partagé" ---
$0{,}05 \div 5 = 0{,}01$.
--- etape but="Avec correction" ---
Seul 0,003 passe : 1.
:::

:::carte ref=K07/1 kp=PROB-203.C6:corriger lire=prop-bonferroni titre="La correction de Bonferroni"
Simple, et sévère.
:::

:::estompe ref=K09 kp=PROB-203.C6:corriger montrer=0 titre="Un seuil par rang"
**L'idée** : ranger les valeurs p, et donner à chaque rang un seuil un peu plus large.
--- etape but="Le rang 3" ---
$3 \times 0{,}01 = 0{,}03$.
--- etape but="Le rang 4" ---
$4 \times 0{,}01 = 0{,}04$.
--- etape but="Le dernier qui passe" ---
Le rang 3 : 0,021 est sous 0,03.
:::

:::classer ref=K10 kp=PROB-203.C6:corriger titre="Quelle correction ?"
Que coûte une fausse alerte, dans chaque cas ?
:::

:::piege ref=K11 kp=PROB-203.C6:corriger confiance=oui titre="« Un seul test, promis »"
Un seul calcul, c'est vrai.
--- apres ---
On appelle cela des **essais cachés**. Ils sont partout dans les tests de stratégies.
:::

:::recap refs=P2,K12/1 kp=PROB-203.C6:corriger titre="Des seuils plus justes"
:::

## Renverser la question {#S4}

:::predire ref=K13 kp=PROB-203.C6:renverser figure=un-sur-mille titre="Le test sonne"
Mille personnes. Une seule est malade.
--- apres ---
« Sonner quand on est malade » et « être malade quand cela sonne » sont deux probabilités différentes.
:::

:::estompe ref=K14 kp=PROB-203.C6:renverser montrer=0 titre="Mille idées de placement"
**L'idée** : compter des idées, au lieu de multiplier des pourcentages.
--- etape but="Les bonnes qui passent" ---
$0{,}80 \times 50 = 40$.
--- etape but="Les mauvaises qui passent" ---
$0{,}05 \times 950 = 47{,}5$.
--- etape but="La part de bonnes" ---
$40 \div 87{,}5 \approx 0{,}457$.
:::

:::carte ref=K15/1 kp=PROB-203.C6:renverser lire=prop-bayes titre="La part des fausses"
Parmi les découvertes seulement.
:::

:::piege ref=K16 kp=PROB-203.C6:renverser confiance=oui titre="« Sûr à 97 % »"
La phrase la plus fréquente, et la plus fausse.
--- apres ---
La valeur p parle des données, si l'idée est fausse. Elle ne parle pas de l'idée.
:::

:::recap refs=P3,K15/2 kp=PROB-203.C6:renverser titre="Vraies et fausses découvertes"
:::

## Mettre à jour une croyance {#S5}

:::predire ref=K17 kp=PROB-203.C6:croyance titre="Trois sur trois"
Les mêmes données. La même confiance ?
--- apres ---
Le calcul **bayésien** écrit ce point de départ noir sur blanc, puis le corrige avec les données.
:::

:::estompe ref=K18 kp=PROB-203.C6:croyance montrer=0 titre="Des visiteurs imaginaires"
**L'idée** : représenter ce que l'on croit par quelques essais imaginés, puis ajouter les vrais.
--- etape but="Les succès" ---
$1 + 6 = 7$.
--- etape but="Les essais" ---
$2 + 8 = 10$.
--- etape but="Le taux" ---
$7 \div 10 = 0{,}7$.
:::

:::carte ref=K19/1 kp=PROB-203.C6:croyance figure=avant-apres-croyance lire=prop-beta titre="Avant, après"
La courbe se resserre : tu en sais davantage.
:::

:::piege ref=K20 kp=PROB-203.C6:croyance confiance=oui titre="Zéro échec"
Huit lancements, huit réussites.
--- apres ---
Un départ, même léger, évite d'écrire « impossible » après huit essais.
:::

:::carte ref=K21 kp=PROB-203.C6:croyance titre="Une par une, ou d'un coup"
La croyance d'hier est le départ d'aujourd'hui.
:::

:::recap refs=P4,K19/2 kp=PROB-203.C6:croyance titre="Départ plus données"
:::

## Départ ou données : qui gagne ? {#S6}

:::carte ref=K22/1 kp=PROB-203.C6:poids lire=prop-poids titre="Peser les données"
Combien d'essais imaginés, combien de vrais ?
:::

:::predire ref=K23 kp=PROB-203.C6:poids titre="Deux analystes fâchés"
Ils ne sont d'accord sur rien, sauf sur les données.
--- apres ---
Avec peu de données, en revanche, le départ pèse lourd. Il faut alors le montrer.
:::

:::classer ref=K24 kp=PROB-203.C6:poids titre="Crédibilité, ou confiance ?"
Deux intervalles qui se ressemblent, et ne disent pas la même chose.
:::

:::recap refs=P5,K22/2 kp=PROB-203.C6:poids titre="Le poids des données"
:::

## Comme un quant {#S7}

:::carte ref=K27 kp=PROB-203.C6:corriger titre="Une recherche honnête"
Cinq étapes. L'ordre fait tout.
:::

:::carte ref=K26 kp=PROB-203.C6:corriger titre="La meilleure de deux cents"
Une valeur p de 0,0004. De quoi investir ?
:::

:::carte ref=K28 kp=PROB-203.C6:essais titre="Le fonds survivant"
Une brochure très convaincante.
:::

:::carte ref=K25 kp=PROB-203.C6:poids titre="Six pour cent d'alpha, vraiment ?"
Une mesure bruyante face à une croyance prudente.
:::

:::carte ref=K30 kp=PROB-203.C6:poids titre="« C'est subjectif »"
Le reproche classique, et sa réponse.
:::

:::recap refs=K29/1,K12/2 kp=PROB-203.C6:corriger titre="Deux calculs de seuil"
:::
