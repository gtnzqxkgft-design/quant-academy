## Deux millions pour finir l'année {#S1}

:::mission ref=K01 kp=FIN-206.C3:tresorerie retour=S5 titre="La caisse tient-elle ?"
La banquière d'Orvaline veut récupérer 40 M€ par an. L'usine a besoin de nouvelles machines. Et la caisse ? On te demande de vérifier trois ans d'avance.
--- apres ---
Elle tient : 10, puis **2**, puis 11. Mais deux millions, c'est à peine plus d'un jour de ventes. Ton travail n'est pas de dire « ça passe » : c'est de montrer l'année 2, à temps pour négocier.
:::

:::predire ref=K02 kp=FIN-206.C3:echeancier confiance=oui titre="Le dernier jour de l'année"
Le remboursement arrive tout à la fin.
--- apres ---
La dette d'**ouverture** fait les intérêts de l'année. Retiens-le : cette règle évitera un gros ennui un peu plus loin.
:::

:::carte ref=K03/1 kp=FIN-206.C3:echeancier titre="Les intérêts d'une année"
Taux × ce qu'on doit au **début** de l'année.
:::

:::estompe ref=K04 kp=FIN-206.C3:echeancier montrer=1 parties=b,c titre="Dérouler l'échéancier"
Dette de 1 000 M€ à 4,5 %, remboursée de 200 M€ à chaque fin d'année.
--- etape but="Intérêts de l'année 1" ---
$1\,000 \times 4{,}5\,\% = 45$ M€.
--- etape but="Dette à la fin" ---
Seul le remboursement la fait baisser.
--- etape but="Intérêts de l'année 2" ---
Pars de ce qui reste.
:::

:::carte ref=K05/1 kp=FIN-206.C3:echeancier lire=def-echeancier figure=echeancier titre="Une ligne par année"
Ouverture, remboursement, clôture. La clôture d'une année **est** l'ouverture de la suivante.
:::

:::piege ref=K06 kp=FIN-206.C3:echeancier confiance=oui titre="Où passe le remboursement ?"
--- apres ---
Il touche deux lignes : la dette et la caisse. Jamais le résultat.
:::

:::carte ref=K07/1 kp=FIN-206.C3:echeancier titre="Le chèque à la banque"
Pour la caisse, les deux paiements comptent.
:::

:::recap refs=K05/2,P1 kp=FIN-206.C3:echeancier titre="Sans regarder"
:::

## La caisse avance {#S2}

:::predire ref=K08 kp=FIN-206.C3:tresorerie confiance=oui titre="Soixante entrent, la caisse baisse"
Tu connais déjà la caisse produite par l'activité. Il manque le reste.
--- apres ---
Trois familles : l'activité, les investissements, le financement. La caisse additionne les trois.
:::

:::classer ref=K09 kp=FIN-206.C3:tresorerie titre="Monte, baisse, ou rien ?"
Pour chaque événement, demande-toi si un euro entre ou sort **cette année**.
--- apres ---
Le résultat et la caisse ne racontent pas la même histoire.
:::

:::carte ref=K10/1 kp=FIN-206.C3:tresorerie lire=def-caisse titre="La variation de l'année"
$$\text{activité} - \text{machines} - \text{remboursement} - \text{dividendes}$$
On l'ajoute à la caisse d'ouverture.
:::

:::estompe ref=K11 kp=FIN-206.C3:tresorerie montrer=1 parties=b titre="L'année 2, en deux temps"
L'activité produit 77. Machines : 45. Remboursement : 40. Ouverture : 10.
--- etape but="La variation" ---
$77 - 45 - 40 = -8$ M€.
--- etape but="La clôture" ---
On part de l'ouverture.
:::

:::carte ref=K12 kp=FIN-206.C3:tresorerie figure=caisse titre="À toi : cherche le point bas"
La figure montre Orvaline. Fais le même travail pour une autre société.
:::

:::carte ref=K13 kp=FIN-206.C3:tresorerie titre="Deux millions, c'est combien ?"
Un montant ne parle pas tout seul. Compare-le à une journée de ventes.
:::

:::manipuler ref=K14 kp=FIN-206.C3:tresorerie modele=fonction famille=affine m=-2 p=82 niveau=10 x=40 x_min=20 x_max=45 x_pas=1 nom_x="remboursement annuel" nom_y="caisse, fin d'année 2" unite_x=M€ unite_y=M€ sans=racines,formule masquer=antecedent titre="Négocier avec la banquière"
Baisse le remboursement jusqu'à garder 10 M€ de réserve.
:::

:::recap refs=K10/2,P2 kp=FIN-206.C3:tresorerie titre="Sans regarder"
:::

## Le serpent qui se mord la queue {#S3}

:::predire ref=K15 kp=FIN-206.C3:boucle confiance=oui titre="Plus précis, donc mieux ?"
Suis la chaîne : intérêts, résultat, caisse, dette, intérêts…
--- apres ---
Une case qui a besoin d'elle-même ne peut pas démarrer.
:::

:::carte ref=K16 kp=FIN-206.C3:boucle lire=def-boucle figure=boucle titre="D'où vient la boucle"
La dette **moyenne** contient la dette de fin, qui dépend de la caisse, qui dépend des intérêts. La dette d'**ouverture**, elle, est déjà connue.
:::

:::piege ref=K17 kp=FIN-206.C3:boucle confiance=oui titre="Faire taire l'alerte"
--- apres ---
Beaucoup d'équipes interdisent ces boucles. Si l'on en garde une, on prévoit un interrupteur pour la couper.
:::

:::carte ref=K18/1 kp=FIN-206.C3:boucle titre="Le vrai prix d'un emprunt"
Des intérêts en plus baissent aussi l'impôt.
:::

:::recap refs=K18/2,P3 kp=FIN-206.C3:boucle titre="Sans regarder"
:::

## Quand il manque de l'argent {#S4}

:::predire ref=K19 kp=FIN-206.C3:tirage confiance=oui titre="Moins quinze"
Le modèle est propre, tous les signes sont vérifiés. Et pourtant…
--- apres ---
Une caisse négative dans un modèle est un message : **combien** il manque, et **quand**.
:::

:::carte ref=K20/1 kp=FIN-206.C3:tirage lire=def-tirage titre="La ligne de crédit"
La banque promet une somme ; on ne l'utilise que si l'on en a besoin. On **tire** juste assez pour remonter au minimum.
:::

:::carte ref=K21 kp=FIN-206.C3:tirage titre="Une formule pour toutes les années"
Certaines années il manque de l'argent, d'autres non. La même formule doit servir partout.
:::

:::exemple ref=K22 kp=FIN-206.C3:tirage pourquoi_apres=2 titre="Rendre quand on peut"
Caisse avant opération : 35. Ligne tirée : 18. Minimum : 10.
--- etape but="Ce que la caisse permet" ---
On garde le minimum, le reste est disponible.
--- etape but="Ce qu'on doit vraiment" ---
On ne rend jamais plus que ce qu'on a tiré.
--- etape but="Ce qui reste" ---
La caisse après le remboursement.
:::

:::piege ref=K23 kp=FIN-206.C3:tirage confiance=oui titre="Rembourser avec un emprunt"
--- apres ---
On regarde toujours la dette **totale**, moins la caisse.
:::

:::recap refs=K20/2,P4 kp=FIN-206.C3:tirage titre="Sans regarder"
:::

## Dans le classeur {#S5}

:::carte ref=K24 kp=FIN-206.C3:construction titre="Quelle colonne lire ?"
Un cran trop à droite, et la boucle revient.
:::

:::fichier nom=orvaline-dette.xlsx ref=K25 kp=FIN-206.C3:construction titre="À toi : la dette et la caisse" corrige=orvaline-dette-corrige.xlsx
Sur ordinateur, environ 40 minutes. Le résultat est déjà là. Écris l'échéancier, puis la caisse, en année 1, et copie vers la droite. Le résultat net se met à jour dès que tes intérêts existent.
--- apres ---
Ton modèle a maintenant deux états sur trois. Le bilan arrive au chapitre suivant, et il va tout vérifier.
:::

:::carte ref=K26 kp=FIN-206.C3:construction titre="Bouscule ton classeur"
Change une seule hypothèse, sur les trois années. Remets ensuite 40.
:::

:::carte ref=K27 kp=FIN-206.C3:construction titre="Un cas que tu connais"
Encore un test de dix secondes.
:::

:::recap refs=K10/3,K05/3 kp=FIN-206.C3:tresorerie titre="Sans regarder"
:::

## Comme en entretien {#S6}

:::carte ref=K28 kp=FIN-206.C3:tresorerie titre="On emprunte cent"
Un grand classique : suis l'argent à travers les comptes.
:::

:::carte ref=K29 kp=FIN-206.C3:boucle titre="Défends ton choix"
Le recruteur a remarqué ta méthode.
:::

:::carte ref=K30 kp=FIN-206.C3:tresorerie titre="Relis ce candidat"
Trois phrases, une seule erreur.
:::

:::carte ref=K31 kp=FIN-206.C3:tresorerie titre="Vingt pour les actionnaires"
Où le vois-tu passer ?
:::

:::pont ref=K32 kp=FIN-206.C3:tresorerie domaine=physique titre="Vider une cuve"
Un débit entre, un débit sort. Pour savoir quand la cuve sera vide, on divise le volume par la **différence** des débits. Une dette se vide pareil.
:::

:::travail duree=25 titre="Les échéances d'une vraie dette"
Dans le rapport annuel d'une société cotée, cherche le tableau des échéances de la dette. Relève ce qu'elle doit rendre dans l'année, puis dans les cinq ans. Compare avec sa caisse et la caisse produite par son activité.
--- grille ---
- Les montants portent la page et la date de clôture.
- La comparaison dit si l'année qui vient est couverte, et par quoi.
- Les lignes de crédit non utilisées sont citées, si la société les donne.
--- apres ---
Une société peut être très rentable et devoir négocier, simplement parce que tout arrive à échéance la même année.
:::

:::recap refs=K20/3,K07/2 kp=FIN-206.C3:tirage titre="Sans regarder"
:::
