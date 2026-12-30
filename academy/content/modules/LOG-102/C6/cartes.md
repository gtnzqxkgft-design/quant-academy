## Un poste jamais vide {#S1}

:::mission ref=K01 kp=LOG-102.C6:effectif retour=S2 titre="Jour et nuit, toute l'année"
Une usine, un hôpital, un entrepôt : la lumière ne s'éteint pas. Dis un nombre, même au hasard.
--- apres ---
**Trois tranches de huit heures, et pourtant presque deux fois plus de monde.** Tu vas retrouver ce nombre en deux divisions.
:::

:::predire ref=K02 kp=LOG-102.C6:regles titre="Karim enchaîne"
Sur le papier, le poste est tenu. Regarde plutôt Karim.
--- apres ---
**Un planning rempli n'est pas encore un planning possible.** On vérifie chaque personne, pas seulement chaque case.
:::

## Combien de personnes ? {#S2}

:::estompe ref=K03 kp=LOG-102.C6:effectif montrer=0 titre="Un poste, une semaine"
**L'idée** : compter des heures, pas des tranches.
--- etape but="Les heures du poste" ---
Une journée, puis sept.
--- etape but="Les contrats" ---
Chaque personne en apporte 35.
:::

:::exemple ref=K04/3 kp=LOG-102.C6:effectif pourquoi_apres=1 titre="Quatorze heures, six jours"
Un magasin ouvre 14 heures par jour, 6 jours par semaine.
--- etape but="Les heures de la semaine" ---
$14 \times 6 = 84$.
--- etape but="Les contrats" ---
$84 \div 35 = 2{,}4$.
:::

:::carte ref=K05 kp=LOG-102.C6:effectif titre="Quatre virgule huit"
On n'embauche pas huit dixièmes d'une personne. Ou bien si ?
:::

:::carte ref=K06 kp=LOG-102.C6:effectif titre="La même question sur un an"
Les congés et les jours fériés sont déjà retirés du nombre d'heures.
:::

:::piege ref=K07 kp=LOG-102.C6:effectif confiance=oui titre="Trois fois huit"
Le calcul tient sur un ticket de caisse. Il a l'air juste.
--- apres ---
Dessine les 21 cases d'une semaine. **Une personne en remplit cinq.** À trois, combien de cases restent vides ?
:::

:::recap refs=P1,K04/1 kp=LOG-102.C6:effectif titre="Des heures, puis des contrats"
:::

## Compter les absents {#S3}

:::estompe ref=K08 kp=LOG-102.C6:absences montrer=0 titre="Dix pour cent d'heures perdues"
**L'idée** : diviser par les heures vraiment travaillées.
--- etape but="Une personne" ---
Que reste-t-il de ses 1 600 heures ?
--- etape but="L'équipe" ---
Partage le besoin avec ce nombre-là.
:::

:::exemple ref=K09/3 kp=LOG-102.C6:absences pourquoi_apres=1 titre="Douze présents"
Il faut 12 personnes sur place. 4 % sont absentes en moyenne.
--- etape but="La part présente" ---
$100 - 4 = 96$ %, soit $0{,}96$.
--- etape but="L'équipe" ---
$12 \div 0{,}96 = 12{,}5$. Vérifie : $12{,}5 \times 0{,}96 = 12$.
:::

:::carte ref=K10 kp=LOG-102.C6:absences titre="Trois heures avant la nuit"
Le téléphone sonne. La machine, elle, ne s'arrête pas.
:::

:::carte ref=K11 kp=LOG-102.C6:absences titre="Le prix d'un remplaçant"
Seul le supplément compte ici.
:::

:::classer ref=K12 kp=LOG-102.C6:absences titre="Prévu, pas prévu"
Deux absences, deux préparations.
:::

:::piege ref=K13 kp=LOG-102.C6:absences confiance=oui titre="Juste assez"
Le tableau est plein. Chaque nom a sa case, chaque case a son nom.
--- apres ---
Combien coûte une personne de réserve ? Et combien coûte une nuit sans personne ? **Les deux se chiffrent.** Compare avant de choisir.
:::

:::recap refs=P2,K09/1 kp=LOG-102.C6:absences titre="Diviser par les présents"
:::

## Contrôler le planning {#S4}

:::estompe ref=K14 kp=LOG-102.C6:regles montrer=0 titre="Le lundi de Léa"
**L'idée** : deux contrôles, la journée puis le repos.
--- etape but="La journée" ---
De l'arrivée au départ, sans la pause.
--- etape but="Le repos" ---
Jusqu'à minuit, puis après minuit.
--- etape but="La correction" ---
Quel horaire peux-tu déplacer ?
:::

:::exemple ref=K15/3 kp=LOG-102.C6:regles pourquoi_apres=1 titre="De 21 h à 7 h"
Une personne finit à 21 h et reprend à 7 h.
--- etape but="Avant minuit" ---
$24 - 21 = 3$ heures.
--- etape but="Après minuit" ---
7 heures. En tout : 10, donc moins que 11.
:::

:::manipuler ref=K16 kp=LOG-102.C6:regles modele=fonction famille=affine m=1 p=2 niveau=11 x=0 x_min=0 x_max=14 x_pas=1 y_min=0 y_max=16 nom_x="heure de reprise" nom_y="heures de repos" sans=formule,racines masquer=antecedent titre="Laisse dormir"
Tu as fini à 22 h. Le trait marque les 11 heures demandées.
:::

:::carte ref=K17 kp=LOG-102.C6:regles titre="Un mois chargé"
Une moyenne se calcule sur les douze semaines, pas sur les plus dures.
:::

:::carte ref=K18 kp=LOG-102.C6:regles titre="Douze fois quarante-huit"
Deux règles regardent la même équipe, à deux distances.
:::

:::piege ref=K19 kp=LOG-102.C6:regles confiance=oui titre="Il a signé"
Il insiste. Il veut les heures, et la paie qui va avec.
--- apres ---
Qui protège quelqu'un de fatigué, quand il dit que ça va ? **Il existe des dérogations** : accord collectif, autorisation, urgence. Chacune a sa procédure. Avant d'en utiliser une, demande au service du personnel.
:::

:::recap refs=P3,K15/2 kp=LOG-102.C6:regles titre="Le repos d'abord"
:::

## Un planning qui tient {#S5}

:::estompe ref=K20 kp=LOG-102.C6:partage montrer=0 titre="Les cent nuits d'Inès"
**L'idée** : comparer chacun à la part égale.
--- etape but="La part égale" ---
Toutes les nuits, partagées en cinq.
--- etape but="L'écart" ---
Ce qu'Inès a fait en plus.
--- etape but="La suite" ---
Que faut-il pour que cela se voie plus tôt ?
:::

:::exemple ref=K21/3 kp=LOG-102.C6:partage pourquoi_apres=1 titre="Vingt semaines à quatre"
Une nuit à tenir chaque jour, pendant 20 semaines, à 4 personnes.
--- etape but="Toutes les nuits" ---
$7 \times 20 = 140$.
--- etape but="La part de chacun" ---
$140 \div 4 = 35$.
:::

:::carte ref=K22 kp=LOG-102.C6:partage figure=releve titre="Six heures pile"
Regarde l'endroit où les deux barres se touchent.
:::

:::carte ref=K23 kp=LOG-102.C6:partage titre="Le prix de la relève"
Quelques minutes, trois fois par jour, toute l'année.
:::

:::carte ref=K24 kp=LOG-102.C6:partage titre="Le planning de mars"
Quelqu'un doit réserver un train, une garde d'enfant, un dentiste.
:::

:::carte ref=K25 kp=LOG-102.C6:partage titre="Le soir de Noël"
Le poste doit être tenu. Personne ne lève la main.
:::

:::piege ref=K26 kp=LOG-102.C6:partage confiance=oui titre="Le logiciel a dit oui"
Toutes les cases sont vertes.
--- apres ---
Que vérifie un logiciel ? **Ce qu'on lui a demandé.** Si personne ne lui a parlé des week-ends, il ne dira rien des week-ends.
:::

:::recap refs=P4,K21/2 kp=LOG-102.C6:partage titre="À parts égales"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=LOG-102.C6:effectif titre="« Un poste jour et nuit ? »"
On attend un nombre, et le chemin qui y mène.
--- apres ---
Ajoute la suite : **quel est le taux d'absence ici ?** La réponse exacte en dépend.
:::

:::predire ref=K28 kp=LOG-102.C6:absences titre="« Chaque absence s'improvise »"
Une absence surprend. Dix par mois, beaucoup moins.
--- apres ---
**Ce qui revient chaque mois se prévoit**, même sans savoir qui sera absent.
:::

:::carte ref=K29 kp=LOG-102.C6:regles titre="« Comment contrôlez-vous ? »"
Du plus court au plus long.
:::

:::carte ref=K30 kp=LOG-102.C6:partage titre="« Ils se disputent »"
Chacun est sûr d'en faire plus que l'autre.
:::

:::recap refs=K17/2,K23/2 kp=LOG-102.C6:partage titre="Avant de partir"
:::
