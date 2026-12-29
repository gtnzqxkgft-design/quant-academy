## Trois ans plus tard {#S1}

:::mission ref=K01 kp=FIN-202.C3:ventes retour=S8 titre="Le chiffre que tout le monde attend"
Ton chef passe la tête : « Kessara, dans trois ans, ça vend combien ? » Tu as une heure.
--- apres ---
Une prévision se **construit**, brique par brique. Chaque brique a une source, un prix et un risque. C'est ce qui la rend discutable, donc utile.
:::

:::predire ref=K09 kp=FIN-202.C3:marge titre="Un vol de plus"
Le siège est loué, les ingénieurs sont payés, le pas de tir existe.
--- apres ---
Retiens ce réflexe : prévoir une marge, c'est d'abord séparer ce qui **bouge** de ce qui ne bouge pas.
:::

## Les ventes, brique par brique {#S2}

:::carte ref=K02/1 kp=FIN-202.C3:ventes figure=briques lire=def-brique titre="Compter avant de prévoir"
Des fusées, des vols, un prix. Rien d'autre.
:::

:::estompe ref=K05 kp=FIN-202.C3:ventes montrer=0 titre="Par le haut"
**L'idée** : partir du marché, et redescendre jusqu'aux vols.
--- etape but="Le marché" ---
$1\,000 \times 1{,}2 = 1\,200$ M€.
--- etape but="La part" ---
$14$ % de $1\,200$ : $168$ M€.
--- etape but="Les vols" ---
$\frac{168}{12} = 14$ vols.
:::

:::carte ref=K03/1 kp=FIN-202.C3:ventes titre="Plus de vols, et plus chers"
Deux hausses en même temps. Elles ne s'ajoutent pas tout à fait.
:::

:::carte ref=K04/1 kp=FIN-202.C3:ventes titre="Ce qui est déjà signé"
Un carnet de commandes, c'est de l'avenir qu'on peut lire.
:::

:::piege ref=K06 kp=FIN-202.C3:ventes confiance=oui titre="La ligne qui monte toujours"
Il suffit de tirer la formule vers la droite. Le tableur ne proteste jamais.
--- apres ---
Aucune croissance rapide ne dure. Fais-la **ralentir** dans ton modèle, année après année, vers celle du marché.
:::

:::recap refs=P1,K02/2,K03/2 titre="Des ventes solides"
:::

## La marge {#S3}

:::carte ref=K07/1 kp=FIN-202.C3:marge lire=def-levier titre="Ce que laisse un vol"
Le prix d'un vol, ce qu'il consomme, puis tout le reste.
:::

:::manipuler modele=fonction famille=affine m=7 p=-56 x=3 x_min=0 x_max=16 x_pas=1 y_min=-60 y_max=60 nom_x="vols dans l'année" nom_y="EBITDA (M€)" nom_zero="ne perd plus rien" sans=formule masquer=racines ref=K08 kp=FIN-202.C3:marge titre="Remplir le calendrier"
Ajoute des vols, un par un.
--- apres ---
Au-delà de ce point, **chaque** vol tombe presque en entier dans la poche. En dessous, chaque vol annulé fait mal.
:::

:::estompe ref=K10 kp=FIN-202.C3:marge montrer=0 titre="Deux vols, et tout change"
**L'idée** : calculer deux fois, puis comparer.
--- etape but="Avec 12 vols" ---
$84 - 56 = 28$ M€.
--- etape but="Avec 14 vols" ---
$98 - 56 = 42$ M€.
--- etape but="La hausse" ---
$\frac{14}{28} = 50$ %.
:::

:::recap refs=P2,K07/2 kp=FIN-202.C3:marge titre="Fixe et variable"
:::

## L'argent, pas le bénéfice {#S4}

:::classer ref=K13 kp=FIN-202.C3:tresorerie titre="Résultat, caisse, ou les deux ?"
Demande-toi deux choses : y a-t-il une charge ? Y a-t-il un virement ?
:::

:::carte ref=K12/1 kp=FIN-202.C3:tresorerie lire=def-bfr titre="Grandir immobilise de l'argent"
Plus de clients, donc plus de factures en attente.
:::

:::carte ref=K11/1 kp=FIN-202.C3:tresorerie figure=cascade titre="Ce qui reste à la fin"
Quatre marches à descendre. Ne saute pas la dernière.
:::

:::piege ref=K14 kp=FIN-202.C3:tresorerie confiance=oui titre="Riche et à sec"
Deux lignes de ton modèle vont en sens contraire.
--- apres ---
Regarde toujours la **date** où l'argent part. La croissance se paie avant de rapporter.
:::

:::recap refs=P3,K29/1,K12/2 titre="Combien de temps tient-elle ?"
:::

## Boucler {#S5}

:::carte ref=K15/1 kp=FIN-202.C3:bouclage lire=prop-dette titre="La dette, d'une année à l'autre"
Le flux de l'année a une destination.
:::

:::carte ref=K16/1 kp=FIN-202.C3:bouclage titre="La part des actionnaires"
Ce qu'on gagne, moins ce qu'on distribue.
:::

:::classer ref=K17 kp=FIN-202.C3:bouclage titre="La deuxième trace"
Chaque événement a déjà touché le résultat ou la caisse. Trouve son autre trace.
:::

:::piege ref=K18 kp=FIN-202.C3:bouclage confiance=oui titre="Il boucle !"
Tu as cherché l'erreur toute la soirée. L'écart affiche enfin zéro.
--- apres ---
Un bilan qui boucle, c'est le **début** du travail : maintenant, attaque les hypothèses.
:::

:::recap refs=P4,K30/1,K15/2 titre="À la fin de l'année"
:::

## Est-ce crédible ? {#S6}

:::predire ref=K27 kp=FIN-202.C3:credibilite titre="Dans un an, la vérité"
Tu gardes une copie de ton modèle. Un an passe.
--- apres ---
Garde toujours tes anciennes prévisions. Les relire, c'est ce qui fait progresser un analyste.
:::

:::classer ref=K20 kp=FIN-202.C3:credibilite titre="Trois lignes suspectes"
Lis comme quelqu'un qui n'a pas envie de te croire.
:::

:::carte ref=K19/1 kp=FIN-202.C3:credibilite titre="Ce que ton modèle dit tout bas"
Deux croissances tapées dans deux cases. Ensemble, elles racontent autre chose.
:::

:::carte ref=K21/1 kp=FIN-202.C3:credibilite titre="Des machines qui fondent"
On investit moins qu'on n'use. Regarde où cela mène.
:::

:::carte ref=K28/1 kp=FIN-202.C3:ventes titre="La promesse de la direction"
Traduis-la en croissance annuelle. Ensuite seulement, tu jugeras.
:::

:::recap refs=P5,K19/2 kp=FIN-202.C3:credibilite titre="Relire son modèle"
:::

## L'hypothèse qui pèse {#S7}

:::predire ref=K24 kp=FIN-202.C3:sensibilite titre="Un pour cent, mais de quoi ?"
Deux boutons, un seul doigt.
--- apres ---
C'est pour cela qu'on demande toujours : cette société peut-elle **choisir** son prix ?
:::

:::carte ref=K25/1 kp=FIN-202.C3:sensibilite titre="L'effet prix, en millions"
Les vols ne changent pas. Leurs coûts non plus.
:::

:::exemple ref=K23/1 kp=FIN-202.C3:sensibilite pourquoi_apres=3 titre="Jusqu'au bénéfice par action"
Exemple : résultat avant impôt et intérêts $40$ M€, intérêts $8$ M€, impôt $25$ %, $15$ millions d'actions. À toi ensuite.
--- etape but="Après la banque" ---
$40 - 8 = 32$ M€.
--- etape but="Après l'État" ---
$32 \times 0{,}75 = 24$ M€.
--- etape but="Par action" ---
$\frac{24}{15} = 1{,}60$ €.
:::

:::carte ref=K22/1 kp=FIN-202.C3:sensibilite titre="Le prix d'une erreur"
Un petit point de marge. Suis-le jusqu'en bas.
:::

:::recap refs=P6,K25/2,K22/2 titre="Ce qui pèse"
:::

## Comme en entretien {#S8}

:::carte ref=K26 kp=FIN-202.C3:sensibilite titre="« Quelles hypothèses ? »"
Ton modèle a deux cents lignes. Tu as trente secondes.
:::

:::carte ref=K07/3 kp=FIN-202.C3:marge titre="« Et l'EBITDA ? »"
De tête, sans tableur.
:::

:::carte ref=K11/2 kp=FIN-202.C3:tresorerie titre="« Et en argent ? »"
L'EBITDA ne se dépense pas. Continue la descente.
:::

:::carte ref=K23/2 kp=FIN-202.C3:sensibilite titre="« Et par action ? »"
L'ordre des soustractions compte.
:::

:::recap refs=K30/2,K04/2,K28/2 kp=FIN-202.C3:ventes titre="Trois calculs d'affilée"
:::
