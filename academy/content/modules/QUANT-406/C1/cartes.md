## 91 % de réussite {#S1}

:::mission ref=K01 kp=QUANT-406.C1:temps retour=S4 titre="91 %"
Toute l'équipe s'est levée. Quelqu'un parle déjà d'argent.
--- apres ---
**Apprendre sur les marchés, c'est apprendre dans le temps.** On regarde en arrière, on prévoit en avant, et l'on coupe entre les deux. Le reste est un signal faible, dans beaucoup de bruit.
:::

:::predire ref=K02 kp=QUANT-406.C1:signal titre="52 sur 100"
Une pièce fait presque aussi bien.
--- apres ---
**En finance, un petit avantage répété vaut mieux qu'une grande certitude.** Reste à savoir s'il est réel, et s'il paie les frais.
:::

## Ce que l'on sait, ce que l'on prévoit {#S2}

:::exemple ref=K03/3 kp=QUANT-406.C1:cible pourquoi_apres=1 titre="Soixante jours sans réponse"
750 jours de prix. On prévoit à 60 jours.
--- etape but="Le premier jour" ---
Sa réponse est connue : c'est le prix du jour 61.
--- etape but="Les derniers" ---
Les 60 derniers jours attendent encore. Il reste $750 - 60 = 690$ exemples.
:::

:::carte ref=K06 kp=QUANT-406.C1:cible figure=frise titre="À gauche, à droite"
Un trait marque l'instant où tu décides.
:::

:::classer ref=K04 kp=QUANT-406.C1:cible titre="Ce matin, avant l'ouverture"
Trois nombres se présentent.
:::

:::carte ref=K08 kp=QUANT-406.C1:cible titre="La réponse du jour"
Deux prix, séparés de vingt jours.
:::

:::estompe ref=K05 kp=QUANT-406.C1:cible montrer=2 titre="Fabriquer les réponses"
**L'idée** : chaque jour reçoit le rendement qui vient après lui.
--- etape but="Les jours possibles" ---
On s'arrête `h` jours avant la fin.
--- etape but="La liste" ---
Une réponse par jour, arrondie.
--- etape but="La réponse" ---
Quels sont les deux prix à comparer ?
:::

:::piege ref=K07 kp=QUANT-406.C1:cible confiance=oui titre="« Ça marche très bien ! »"
La courbe est splendide. L'information est publique.
--- apres ---
Comment éviter ce piège une fois pour toutes ? **Ajoute à chaque colonne l'heure où elle est connue.** Le programme refuse alors toute colonne plus tardive que la décision.
:::

:::recap refs=P1,K03/1 kp=QUANT-406.C1:cible titre="Avant, après"
:::

## Un signal très faible {#S3}

:::exemple ref=K09/3 kp=QUANT-406.C1:signal pourquoi_apres=1 titre="Une corrélation de 0,2"
Une corrélation de 0,2 serait déjà exceptionnelle pour le lendemain.
--- etape but="Le carré" ---
$0{,}2^2 = 0{,}04$.
--- etape but="Ce qui reste" ---
4 % expliqués, 96 % de bruit. Sur un nuage de points, l'œil ne verrait presque rien.
:::

:::carte ref=K10 kp=QUANT-406.C1:signal titre="Après les frais"
Un euro par pari, et un petit péage.
:::

:::carte ref=K11 kp=QUANT-406.C1:signal lire=prop-nombre titre="La force du nombre"
Un avantage minuscule, neuf cents fois.
:::

:::estompe ref=K12 kp=QUANT-406.C1:signal montrer=2 titre="Le bon signe"
**L'idée** : on compte les jours où la prévision et la réalité vont dans le même sens.
--- etape but="Le parcours" ---
Prévu et réel, deux par deux.
--- etape but="La part" ---
Le compte, divisé par le nombre de jours.
--- etape but="Le test" ---
Quand deux nombres ont-ils le même signe ?
:::

:::carte ref=K13 kp=QUANT-406.C1:signal titre="0,4 %"
Un résultat minuscule, sur des données neuves.
:::

:::piege ref=K14 kp=QUANT-406.C1:signal confiance=oui titre="« 35 %, sur des données neuves »"
Il l'a relancé trois fois. Toujours 35 %.
--- apres ---
Par où chercher la fuite ? **Retire les colonnes une par une.** Celle dont l'absence fait tout tomber est la coupable, presque à chaque fois.
:::

:::recap refs=P2,K09/1 kp=QUANT-406.C1:signal titre="Le signal"
:::

## Couper dans le temps {#S4}

:::exemple ref=K15/3 kp=QUANT-406.C1:temps pourquoi_apres=1 titre="Un écart de soixante jours"
2 000 jours. On apprend sur 1 500, avec des réponses à 60 jours.
--- etape but="Pourquoi un écart" ---
La réponse du jour 1 500 utilise le prix du jour 1 560.
--- etape but="Les jours notés" ---
$2\,000 - 1\,500 - 60 = 440$ jours, que le modèle n'a jamais vus, même de loin.
:::

:::carte ref=K16 kp=QUANT-406.C1:temps titre="Une recherche honnête"
Cinq gestes. La dernière période attend dans un tiroir.
:::

:::carte ref=K17 kp=QUANT-406.C1:temps titre="Deux morceaux, un trou"
Quelques lignes, et une frontière à placer.
:::

:::carte ref=K18 kp=QUANT-406.C1:temps titre="Une seule note"
Bonne note, ou bonne année ?
:::

:::carte ref=K19 kp=QUANT-406.C1:temps titre="Avancer la coupure"
On apprend, on note, on avance. Combien de fois ?
:::

:::piege ref=K20 kp=QUANT-406.C1:temps confiance=oui titre="« Le meilleur de trente »"
57 %, sur la période que personne n'avait apprise.
--- apres ---
La période est-elle perdue ? **Pour ce choix, oui.** Il reste une solution : attendre. Les trois prochains mois n'ont encore servi à personne.
:::

:::recap refs=P3,K15/1 kp=QUANT-406.C1:temps titre="Le temps"
:::

## Bruit, ou passé trop vieux {#S5}

:::exemple ref=K21/3 kp=QUANT-406.C1:derive pourquoi_apres=1 titre="Neuf cents jours, et l'on doute"
Le rendement varie de 1,5 % par jour. On regarde 900 jours, soit plus de trois ans.
--- etape but="L'erreur type" ---
$1{,}5 / \sqrt{900} = 0{,}05$ %.
--- etape but="À quoi la comparer" ---
Une moyenne de 0,04 % par jour ferait environ 10 % par an. Elle est plus petite que l'erreur : trois ans ne suffisent pas à la voir.
:::

:::classer ref=K22 kp=QUANT-406.C1:derive titre="Quelle maladie ?"
Trois modèles, trois façons de se tromper.
:::

:::manipuler modele=fonction famille=trinome ref=K23 kp=QUANT-406.C1:derive a=0.5 b=-4 c=12 x=0 x_min=0 x_max=8 x_pas=1 y_min=0 y_max=14 nom_x="réglages libres" nom_y="erreur, données neuves" sans=racines,delta,formule masquer=sommet titre="Ni trop, ni trop peu"
Ajoute des réglages au modèle. Où l'erreur est-elle la plus basse ?
--- apres ---
**À gauche, trop raide. À droite, trop nerveux.** Plus il y a de bruit, plus le bas de la courbe glisse vers la gauche.
:::

:::carte ref=K24 kp=QUANT-406.C1:derive titre="Oublier le vieux"
Une fenêtre qui avance, et laisse tomber le passé.
:::

:::carte ref=K25 kp=QUANT-406.C1:derive titre="Par quoi commencer ?"
Un murmure, dans une salle qui hurle.
:::

:::piege ref=K26 kp=QUANT-406.C1:derive confiance=oui titre="« Depuis 1950 »"
Vingt mille jours de données. Qui dit mieux ?
--- apres ---
Existe-t-il un entre-deux ? **Donner plus de poids aux jours récents**, et de moins en moins aux anciens. Le passé compte encore, à voix basse.
:::

:::recap refs=P4,K21/1 kp=QUANT-406.C1:derive titre="Bruit et changement"
:::

## Comme un quant {#S6}

:::predire ref=K27 kp=QUANT-406.C1:cible titre="« Quand le saviez-vous ? »"
Première question, avant même de regarder ton score.
--- apres ---
Prends un de tes projets et écris **l'heure à côté de chaque colonne**. S'il manque une heure, tu as trouvé ta prochaine tâche.
:::

:::predire ref=K28 kp=QUANT-406.C1:signal titre="« 0,3 %, c'est ridicule »"
Il sourit. Il attend de voir si tu te défends, ou si tu t'excuses.
--- apres ---
Garde ce raccourci en tête : **une corrélation de 0,05 explique 0,25 %, et de 0,1, 1 %**. Tu pourras convertir n'importe quel chiffre pendant l'échange.
:::

:::carte ref=K29 kp=QUANT-406.C1:temps titre="« Et au hasard ? »"
La méthode que l'on apprend partout ailleurs.
:::

:::carte ref=K30 kp=QUANT-406.C1:derive titre="« Il ne marche plus »"
Trois mauvais mois de suite.
:::

:::recap refs=K03/2,K15/2 kp=QUANT-406.C1:temps titre="Avant de partir"
:::
