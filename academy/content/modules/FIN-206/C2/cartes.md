## Cent millions de plus {#S1}

:::mission ref=K01 kp=FIN-206.C2:autofinancee retour=S5 titre="Combien en caisse ?"
Le carnet de commandes d'Orvaline est plein : 100 M€ de ventes en plus l'an prochain. L'associé débouche déjà le champagne. Toi, tu regardes la caisse.
--- apres ---
**Zéro.** L'impôt prend 5, le BFR retient 15 : les 20 d'EBITDA y passent. Et il reste à payer les machines et la banque : ce sera l'affaire du chapitre suivant.
:::

:::predire ref=K02 kp=FIN-206.C2:cascade confiance=oui titre="Vingt pour cent partout ?"
Les dotations et les intérêts, eux, n'ont presque pas bougé.
--- apres ---
Les charges fixes grossissent les hausses. Et les baisses aussi.
:::

:::carte ref=K03/1 kp=FIN-206.C2:cascade titre="La première marche"
Tout part des ventes. L'EBITDA s'en déduit avec **une** hypothèse : la marge.
:::

:::estompe ref=K04 kp=FIN-206.C2:cascade montrer=1 parties=b,c titre="Descendre l'escalier"
Année 1 : ventes 500, marge 20 %, dotations 30, intérêts 10, impôt 25 %.
--- etape but="L'EBITDA" ---
$500 \times 20\,\% = 100$ M€.
--- etape but="Avant impôt" ---
Deux charges à retirer, l'une après l'autre.
--- etape but="Après impôt" ---
Il reste les trois quarts.
:::

:::carte ref=K05/1 kp=FIN-206.C2:cascade lire=def-cascade figure=escalier titre="Toujours dans cet ordre"
Dotations, intérêts, **puis** impôt : l'État calcule sa part sur ce qui reste après les deux premières.
:::

:::piege ref=K06 kp=FIN-206.C2:cascade confiance=oui titre="Plus de ventes, même usine"
--- apres ---
Les dotations suivent le plan d'achat des machines. Le modèle les lit dans les hypothèses, sans les lier aux ventes.
:::

:::carte ref=K07 kp=FIN-206.C2:cascade titre="Une année dans le rouge"
Une formule copiée ne sait pas qu'un impôt négatif est étrange.
:::

:::recap refs=K03/2,P1 kp=FIN-206.C2:cascade titre="Sans regarder"
:::

## L'argent qui attend {#S2}

:::predire ref=K08 kp=FIN-206.C2:bfr-niveau confiance=oui titre="De 60 à 75"
Le BFR monte. Que voit-on sur le compte en banque ?
--- apres ---
Le BFR est un **niveau**. La caisse, elle, ne sent que son **changement**.
:::

:::carte ref=K09/1 kp=FIN-206.C2:bfr-niveau lire=def-bfr-prevu figure=niveau titre="Des jours aux euros"
$$\text{BFR} = \frac{\text{ventes}}{360} \times \text{jours}$$
On prévoit le niveau de chaque année, puis on fait la différence.
:::

:::estompe ref=K10 kp=FIN-206.C2:bfr-niveau montrer=1 parties=b,c titre="Deux niveaux, un effet"
54 jours chaque année. Ventes : 500, puis 600.
--- etape but="Niveau de l'année 1" ---
$\frac{500 \times 54}{360} = 75$ M€.
--- etape but="Niveau de l'année 2" ---
Même délai, ventes plus grandes.
--- etape but="Effet sur la caisse" ---
Compare les deux, et choisis le bon signe.
:::

:::manipuler ref=K11 kp=FIN-206.C2:bfr-niveau modele=fonction famille=affine m=0.15 p=0 niveau=99 x=400 x_min=300 x_max=800 x_pas=10 nom_x="ventes" nom_y="BFR" unite_x=M€ unite_y=M€ sans=racines,formule masquer=antecedent titre="Fais grossir les ventes"
Le délai reste à 54 jours. Avance jusqu'à la ligne des 99 M€.
:::

:::piege ref=K12 kp=FIN-206.C2:bfr-niveau confiance=oui titre="Soixante millions, tous les ans ?"
--- apres ---
Un BFR qui ne bouge pas ne coûte rien de plus.
:::

:::predire ref=K13 kp=FIN-206.C2:bfr-niveau confiance=oui titre="Un gros client s'en va"
Mauvaise nouvelle pour les ventes. Et pour la caisse, cette année ?
--- apres ---
C'est un piège classique : une caisse qui monte peut cacher une activité qui rétrécit.
:::

:::carte ref=K14 kp=FIN-206.C2:bfr-niveau titre="À toi : les clients traînent"
Cette fois, les ventes ne bougent pas du tout.
:::

:::recap refs=K09/2,P2 kp=FIN-206.C2:bfr-niveau titre="Sans regarder"
:::

## Du résultat à la caisse {#S3}

:::piege ref=K18 kp=FIN-206.C2:flux confiance=oui titre="Gagner n'est pas encaisser"
--- apres ---
Entre les deux, il y a des charges sans paiement et des ventes sans encaissement.
:::

:::classer ref=K15 kp=FIN-206.C2:flux titre="Rajouter, retirer, ailleurs ?"
On part du résultat net. Pour chaque ligne, demande-toi : un euro a-t-il bougé, et l'a-t-on déjà compté ?
--- apres ---
Deux corrections suffisent ici : les dotations et la variation du BFR.
:::

:::exemple ref=K16 kp=FIN-206.C2:flux pourquoi_apres=1 titre="L'année 2 d'Orvaline"
Résultat net 60, dotations 32, BFR en hausse de 15.
--- etape but="Rendre ce qui n'est pas sorti" ---
Les dotations avaient baissé le résultat sans toucher la caisse : on les rajoute.
--- etape but="Retirer ce qui est bloqué" ---
La hausse du BFR, c'est de l'argent encore chez les clients ou dans les stocks.
:::

:::carte ref=K17/1 kp=FIN-206.C2:flux lire=def-flux titre="La caisse de l'activité"
$$\text{net} + \text{dotations} - \text{hausse du BFR}$$
Si le BFR **baisse**, le dernier terme change de signe tout seul.
:::

:::pont ref=K28 kp=FIN-206.C2:bfr-niveau domaine=maths titre="Une droite qui passe par zéro"
Avec un délai constant, le BFR est **proportionnel** aux ventes. Tu connais déjà ce genre de fonction.
:::

:::recap refs=K17/2,P3 kp=FIN-206.C2:flux titre="Sans regarder"
:::

## La croissance se paie-t-elle ? {#S4}

:::carte ref=K19 kp=FIN-206.C2:autofinancee figure=cent titre="À toi : et à 72 jours ?"
La figure montre le cas d'Orvaline, à 54 jours. Refais-la avec des clients plus lents.
:::

:::manipuler ref=K20 kp=FIN-206.C2:autofinancee modele=fonction famille=affine m=-1 p=81 x=110 x_min=40 x_max=120 x_pas=1 nom_x="délai du BFR" nom_y="caisse en plus" unite_x=jours unite_y=M€ sans=formule masquer=racines titre="Le délai de trop"
Raccourcis le délai jusqu'à ce que la croissance ne prenne plus rien.
:::

:::carte ref=K21/1 kp=FIN-206.C2:autofinancee lire=def-limite titre="Le délai limite"
$$\text{jours limites} = 360 \times \text{marge} \times (1 - \text{impôt})$$
En dessous, grandir rapporte de la caisse. Au-dessus, grandir en demande.
:::

:::carte ref=K22 kp=FIN-206.C2:autofinancee titre="Deux remèdes, un seul bon"
Une société est au-dessus de son délai limite.
:::

:::recap refs=K21/2,P4 kp=FIN-206.C2:autofinancee titre="Sans regarder"
:::

## Tes premières formules {#S5}

:::carte ref=K24 kp=FIN-206.C2:construction titre="Dans quel ordre écrire ?"
Une formule ne peut lire que ce qui existe déjà.
:::

:::carte ref=K23 kp=FIN-206.C2:construction titre="Le signe dans la case"
C'est l'erreur de signe la plus fréquente d'un modèle.
:::

:::fichier nom=orvaline-resultat.xlsx ref=K25 kp=FIN-206.C2:construction titre="À toi : trois ans de résultat" corrige=orvaline-resultat-corrige.xlsx
Sur ordinateur, environ 40 minutes. Les hypothèses sont posées. Écris la colonne de l'année 1, puis copie-la vers la droite. La feuille Contrôles te répond.
--- apres ---
Si une copie donne un résultat étrange, regarde quelle référence a glissé.
:::

:::carte ref=K26 kp=FIN-206.C2:construction titre="Bouscule ton classeur"
Un modèle vivant réagit quand on touche une hypothèse. Remets ensuite 54.
:::

:::carte ref=K27 kp=FIN-206.C2:construction titre="Un test en dix secondes"
Donne au modèle un cas dont tu connais la réponse.
:::

:::recap refs=K17/3,K09/3 kp=FIN-206.C2:flux titre="Sans regarder"
:::

## Comme en entretien {#S6}

:::carte ref=K29 kp=FIN-206.C2:autofinancee titre="Rentable et à sec ?"
Une question d'ouverture très courante.
:::

:::carte ref=K30 kp=FIN-206.C2:flux titre="Dix de dotations en plus"
La plus connue des questions techniques. Prends ton temps sur les signes.
:::

:::carte ref=K31 kp=FIN-206.C2:bfr-niveau titre="Relis ce candidat"
Trois phrases, une seule erreur.
:::

:::carte ref=K32 kp=FIN-206.C2:autofinancee titre="Le calcul de tête"
Pose d'abord ce qui reste après impôt.
:::

:::travail duree=30 titre="Le délai limite d'une vraie société"
Reprends la société cotée du chapitre 1. Calcule son BFR en jours sur deux ans, puis son délai limite avec sa marge d'EBITDA. Dis si sa croissance se paie elle-même.
--- grille ---
- Le BFR vient du bilan : stocks, clients, fournisseurs, avec la page.
- Le délai limite utilise la marge de la même année.
- La conclusion tient en deux phrases, et cite les deux nombres de jours.
--- apres ---
Une grande chaîne de magasins a souvent un BFR négatif : dans ce cas, sa croissance lui apporte de la caisse.
:::

:::recap refs=K21/3,K05/3 kp=FIN-206.C2:autofinancee titre="Sans regarder"
:::
