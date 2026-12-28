## Le bilan qui boite {#S1}

:::mission ref=K01 kp=FIN-206.C4:piste retour=S5 titre="Il manque 30 millions"
Tu as passé la nuit sur ce modèle. Une ligne, tout en bas, affiche « écart : −30 ».
--- apres ---
Un bilan qui ne s'équilibre pas te rend service : il te montre une erreur que personne n'avait vue. Tu lis la première année, le montant, sa moitié, et tu remontes la piste. Le jour où un modèle s'équilibre par bouche-trou, tu n'as plus d'alarme.
:::

:::predire ref=K02 kp=FIN-206.C4:vraisemblance confiance=oui titre="Tout s'équilibre"
Actif : 344. Passif : 344. Tu souffles.
--- apres ---
C'est une alarme, pas un certificat. Elle voit ce qui se **perd** en route, pas ce qui est absurde dès le départ.
:::

## Construire le bilan {#S2}

:::classer ref=K03 kp=FIN-206.C4:bilan-prevu titre="D'où vient chaque ligne ?"
Tout est déjà calculé quelque part. Il reste à relier.
--- apres ---
Le bilan ne contient aucune idée nouvelle : seulement des liens.
:::

:::carte ref=K04/1 kp=FIN-206.C4:bilan-prevu lire=def-prevu figure=bilan-prevu titre="Partir de l'ouverture"
Chaque ligne se lit : ce qu'il y avait, plus ce qui entre, moins ce qui sort.
:::

:::carte ref=K05/1 kp=FIN-206.C4:bilan-prevu titre="La part des actionnaires"
Le résultat net reste dans la société, sauf ce qu'elle verse.
:::

:::estompe ref=K06 kp=FIN-206.C4:bilan-prevu montrer=1 parties=b,c titre="Est-ce que ça tient ?"
Actif : 210, 75 et 10. Passif : 160 et 132.
--- etape but="Additionner l'actif" ---
$210 + 75 + 10 = 295$ M€.
--- etape but="Additionner le passif" ---
Dette, plus capitaux propres.
--- etape but="Comparer" ---
Actif moins passif.
:::

:::piege ref=K07 kp=FIN-206.C4:bilan-prevu confiance=oui titre="La formule qui arrange tout"
--- apres ---
On appelle cela un **bouche-trou**. Si tu en trouves un dans un modèle reçu, méfie-toi de tout le reste.
:::

:::recap refs=K04/2,P1 kp=FIN-206.C4:bilan-prevu titre="Sans regarder"
:::

## L'écart est un indice {#S3}

:::predire ref=K08 kp=FIN-206.C4:piste confiance=oui titre="Trois nombres, une histoire"
Avant de toucher au classeur, regarde-les bien.
--- apres ---
On compare toujours l'écart **nouveau** de chaque année, pas l'écart total.
:::

:::carte ref=K09/1 kp=FIN-206.C4:piste figure=signe-double titre="Un signe à l'envers"
Oublier une ligne crée un écart égal à cette ligne. Et l'écrire avec le mauvais signe ?
:::

:::exemple ref=K10 kp=FIN-206.C4:piste pourquoi_apres=1 titre="Remonter la piste"
Un modèle affiche $+30$, $+60$, $+78$.
--- etape but="Isoler ce qui est nouveau" ---
Année 1 : $30$. Année 2 : $60 - 30 = 30$. Et l'année 3 ?
--- etape but="Chercher ces montants, puis leur moitié" ---
On compare avec les hausses du BFR.
:::

:::classer ref=K11 kp=FIN-206.C4:piste figure=formes-ecart titre="La forme de l'écart"
Regarde les années 1, 2 et 3.
--- apres ---
Avant même le montant, la forme te dit dans quelle colonne ouvrir l'œil.
:::

:::carte ref=K12/1 kp=FIN-206.C4:piste titre="La dette oubliée au bilan"
La caisse a payé la banque. Mais la ligne « dette », elle, n'a pas bougé.
:::

:::estompe ref=K13 kp=FIN-206.C4:piste montrer=1 parties=b titre="Deux pannes qui se cachent"
Dotations oubliées, et BFR à l'envers, dans la même formule.
--- etape but="Additionner les deux effets, année 1" ---
$-30 + 2 \times 15 = 0$. L'alarme se tait !
--- etape but="Regarder l'année suivante" ---
Refais le compte avec 32 et 15, puis ajoute l'écart déjà présent.
:::

:::recap refs=K09/2,P2 kp=FIN-206.C4:piste titre="Sans regarder"
:::

## Ce que l'équilibre ne voit pas {#S4}

:::predire ref=K14 kp=FIN-206.C4:vraisemblance confiance=oui titre="L'erreur invisible"
Une formule a été accrochée une ligne trop haut.
--- apres ---
Une erreur dans le compte de résultat voyage des **deux** côtés du bilan. L'alarme ne sonne pas.
:::

:::carte ref=K15 kp=FIN-206.C4:vraisemblance titre="Combien coûte-t-elle ?"
Avant impôt, Orvaline gagne bien 60 M€.
:::

:::carte ref=K16 kp=FIN-206.C4:vraisemblance lire=def-vraisemblance titre="L'autre alarme"
Un ratio que tu connais d'avance fait un très bon test.
:::

:::piege ref=K17 kp=FIN-206.C4:vraisemblance confiance=oui titre="Avant d'appuyer sur « envoyer »"
--- apres ---
Deux alarmes : l'équilibre, puis les ratios. Elles ne voient pas les mêmes erreurs.
:::

:::carte ref=K18 kp=FIN-206.C4:vraisemblance titre="Un FAUX bien étrange"
À l'écran, les deux totaux sont identiques.
:::

:::recap refs=K12/2,P3 kp=FIN-206.C4:vraisemblance titre="Sans regarder"
:::

## Réparer un modèle {#S5}

:::carte ref=K19 kp=FIN-206.C4:methode-panne titre="Dans l'ordre"
Devant une panne, l'envie est de tout changer. Voici mieux.
:::

:::manipuler ref=K20 kp=FIN-206.C4:methode-panne modele=fonction famille=affine m=2 p=0 niveau=44 x=5 x_min=0 x_max=40 x_pas=1 nom_x="hausse du BFR" nom_y="écart créé" unite_x=M€ unite_y=M€ sans=racines,formule masquer=antecedent titre="La règle de la moitié"
Déplace le point jusqu'au bon écart.
:::

:::estompe ref=K23 kp=FIN-206.C4:methode-panne montrer=1 parties=b titre="Les deux premières pannes, ensemble"
Le classeur en panne affiche $-40$, $-97$, $-138$. Il cache cinq erreurs.
--- etape but="Année 1 : quel montant connais-tu ?" ---
$40$ : c'est le remboursement. La dette du bilan ne diminue jamais. Une fois réparée, il reste $0$, $-17$, $-18$.
--- etape but="Année 2 : comparer le bilan au calcul" ---
Le BFR du bilan est un nombre tapé.
:::

:::fichier nom=orvaline-en-panne.xlsx ref=K21 kp=FIN-206.C4:methode-panne titre="À toi : cinq pannes" corrige=orvaline-en-panne-corrige.xlsx
Sur ordinateur, environ 40 minutes. Deux pannes sont déjà expliquées : il en reste trois. Répare des **formules**, jamais des nombres, et suis la feuille Contrôles.
--- apres ---
Ton modèle a ses trois états, et ils se tiennent. Garde le corrigé : le chapitre suivant le fait travailler.
:::

:::carte ref=K22 kp=FIN-206.C4:methode-panne titre="La plus sournoise"
Dette, BFR tapé, dotations, signe, impôt : tu les as toutes vues.
:::

:::piege ref=K24 kp=FIN-206.C4:methode-panne confiance=oui titre="Presque juste"
--- apres ---
Un bilan est équilibré, ou il ne l'est pas. Il n'y a pas d'entre-deux.
:::

:::recap refs=K05/2,K31 kp=FIN-206.C4:bilan-prevu titre="Sans regarder"
:::

## Une opération, trois états {#S6}

:::predire ref=K25 kp=FIN-206.C4:trois-etats confiance=oui titre="Payé comptant"
Le modèle est un corps : touche un point, et d'autres bougent.
--- apres ---
Chaque opération touche au moins **deux** lignes. Cherche toujours la seconde.
:::

:::piege ref=K26 kp=FIN-206.C4:trois-etats confiance=oui titre="Le dividende à moitié écrit"
--- apres ---
Le signe de l'écart dit quel côté est trop petit.
:::

:::carte ref=K32 kp=FIN-206.C4:trois-etats titre="Acheter sans payer"
Rappel : BFR = stocks + clients − fournisseurs.
:::

:::recap refs=K05/3,P4 kp=FIN-206.C4:trois-etats titre="Sans regarder"
:::

## Comme en entretien {#S7}

:::exemple ref=K27 kp=FIN-206.C4:trois-etats pourquoi_apres=2 titre="« Fais-moi passer 100 M€ dans les trois états »"
La question tombe presque à chaque entretien. Toujours le même ordre.
--- etape but="Le résultat" ---
Les charges de l'année, moins l'impôt économisé.
--- etape but="La caisse" ---
On part du résultat net, on rajoute ce qui n'est pas sorti, puis la machine et l'emprunt.
--- etape but="Le bilan" ---
Machine et caisse à gauche ; dette et capitaux propres à droite.
:::

:::carte ref=K28 kp=FIN-206.C4:methode-panne titre="Dix minutes avant le client"
Ton chef est tendu. Toi, tu as trouvé la piste, mais pas encore la panne.
:::

:::pont ref=K30 kp=FIN-206.C4:vraisemblance domaine=info titre="Le chiffre qui surveille les autres"
Les informaticiens utilisent la même idée : ajouter une information inutile au calcul, mais qui trahit une erreur.
:::

:::carte ref=K29 kp=FIN-206.C4:vraisemblance titre="Relis ce candidat"
Trois phrases. Une seule te ferait lever un sourcil.
:::

:::travail duree=25 titre="Le bilan d'une vraie société"
Prends les comptes publiés d'une société cotée. Vérifie trois liens : les capitaux propres d'une année à l'autre, la caisse du bilan avec celle du tableau de flux, et l'impôt avec le résultat avant impôt.
--- grille ---
- Les trois liens sont écrits avec leurs nombres et leurs pages.
- Chaque différence a une explication, ou un point d'interrogation.
- Tu as calculé le taux d'impôt, et tu l'as comparé au taux normal.
--- apres ---
Dans de vrais comptes, il y a des lignes en plus : rachats d'actions, change, minoritaires. Savoir ce que tu n'expliques pas encore est déjà un résultat.
:::

:::recap refs=K04/3,K12/3 kp=FIN-206.C4:piste titre="Sans regarder"
:::
