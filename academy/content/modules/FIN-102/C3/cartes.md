## Vendu n'est pas encaissé {#S1}

:::mission ref=K01 kp=FIN-102.C3:passage retour=S5 titre="285 000 € de bénéfice, et le compte est à découvert"
La directrice de Cadrelune (exemple fictif), grossiste en pièces et outillage de vélo, ne comprend pas : l'année est la meilleure de son histoire, et la banque l'appelle. Réponds au jugé. À la fin, tu suivras chaque euro.
--- apres ---
En milliers d'euros : $285 + 180 - 358 - 640 + 440 - 120 - 57 = -270$. Le stock et les clients ont pris $358$, l'entrepôt $200$ une fois l'emprunt déduit, les dividendes $57$. Dix jours de ventes de moins à financer rendraient $183$. Vendre plus, aux mêmes délais, aggraverait le trou.
:::

:::predire ref=K02 kp=FIN-102.C3:decalage confiance=oui titre="Une belle vente, livrée ce matin"
Le client paiera dans deux mois. Les pièces étaient en stock, payées depuis longtemps.
--- apres ---
Une vente fait un **produit** le jour de la livraison. L'**encaissement** vient plus tard. Entre les deux, l'entreprise a gagné de l'argent qu'elle n'a pas.
:::

:::carte ref=K03 kp=FIN-102.C3:decalage lire=def-decalage titre="Deux films tournés en même temps"
Le compte de résultat note les **produits** et les **charges** : ce qui a été livré, ce qui a été consommé. Le compte en banque note les **encaissements** et les **décaissements** : ce qui est entré, ce qui est sorti. Mêmes opérations, dates différentes.
:::

:::classer ref=K04 kp=FIN-102.C3:decalage titre="Qui bouge aujourd'hui ?"
Cinq opérations. Pour chacune : le résultat de l'année, le compte en banque, ou les deux ?
--- apres ---
Une seule des cinq touche les deux à la fois. Rembourser un emprunt n'est **pas** une charge ; seuls les intérêts en sont une. Et le loyer de janvier payé en décembre ? C'est une **charge payée d'avance** : le compte baisse maintenant, le résultat en janvier.
:::

:::exemple ref=K05 kp=FIN-102.C3:bfr pourquoi_apres=2 titre="Une affaire à 60 000 €, résolue"
Exemple fictif, en milliers d'euros (k€), TVA laissée de côté. Un grossiste reçoit $100$ de marchandises le 1er janvier et les paie le 1er février. Il les vend $160$ le 1er mars. Le client paie le 1er mai.
--- etape but="Le résultat" ---
$160 - 100 = 60$, gagnés le 1er mars.
--- etape but="Le compte en banque" ---
$-100$ du 1er février au 1er mai, puis $+60$.
--- etape but="L'argent à trouver" ---
$100$ k€ pendant trois mois, pour une affaire pourtant bénéficiaire. Si cette vente se répète chaque mois, il faut financer plusieurs affaires à la fois.
:::

:::piege ref=K06 kp=FIN-102.C3:decalage confiance=oui titre="« La trésorerie monte, donc on gagne »"
--- apres ---
Un emprunt remplit le compte sans enrichir personne. Avant de te réjouir d'une trésorerie qui monte, demande toujours **d'où** vient l'argent.
:::

:::recap refs=K03,P1 titre="Sans regarder"
:::

## L'argent qui dort {#S2}

:::predire ref=K07 kp=FIN-102.C3:bfr titre="Deux commerces, le même bénéfice"
Leurs propriétaires te posent la même question, le même jour. Ne regarde pas ce qu'ils gagnent : regarde **quand** l'argent sort, et quand il rentre.
--- apres ---
Le grossiste avance l'argent de ses clients et de son stock. Plus il grandit, plus il avance. Cette avance permanente porte un nom, et c'est la première question d'un banquier.
:::

:::carte ref=K08 kp=FIN-102.C3:bfr lire=def-bfr figure=bfr-tuyau titre="Le besoin en fonds de roulement"
Le **BFR** est l'argent qui dort dans l'activité :
$$\begin{aligned}\text{BFR} = {} & \text{stock} + \text{créances clients} \\ & - \text{dettes fournisseurs} \\ & - \text{dettes fiscales et sociales}\end{aligned}$$
Les fournisseurs et l'État attendent leur argent : ils en financent une partie. C'est pourquoi on les retranche.
:::

:::classer ref=K09 kp=FIN-102.C3:bfr titre="Le BFR monte, baisse ou ne bouge pas ?"
Quatre nouvelles de la semaine. Pour chacune, demande-toi si l'entreprise avance plus ou moins d'argent qu'avant.
--- apres ---
Une **hausse** du BFR **prend** de l'argent sur le compte. Une baisse en rend. Garde ce sens en tête : c'est là que l'on se trompe de signe.
:::

:::pont domaine=physique ref=K10 kp=FIN-102.C3:jours titre="Le temps qu'une goutte passe dans le lac"
Un volume divisé par un débit donne une durée. Remplace l'eau par des euros : le volume est ce qui dort, le débit est ce que l'entreprise vend chaque jour.
--- apres ---
Un BFR se lit donc en **jours de ventes** : le temps qu'un euro reste coincé entre la dépense et l'encaissement.
:::

:::carte ref=K11 kp=FIN-102.C3:jours lire=prop-jours titre="Le BFR en jours de ventes"
$$\text{jours} = \frac{\text{BFR}}{\text{ventes de l'année}} \times 360$$
Les banques comptent souvent des années de $360$ jours : c'est plus simple, et l'écart est petit. En jours, on compare deux entreprises de tailles différentes, ou la même à deux dates.
:::

:::piege ref=K12 kp=FIN-102.C3:jours confiance=oui titre="62 jours pour être payé, vraiment ?"
Un stagiaire divise les créances par les ventes et sonne l'alarme. Relis ses deux nombres avant de crier.
--- apres ---
Une facture se paie TVA comprise : les créances contiennent la taxe, les ventes du compte de résultat non. Mets les deux dans la même unité avant de diviser.
:::

:::exemple ref=K13 kp=FIN-102.C3:jours pourquoi_apres=2 titre="Dix jours de moins, résolu"
Exemple fictif : Cadrelune vend pour $6\,600$ k€ par an. Que rapporte une baisse de $10$ jours de son BFR ?
--- etape but="Un jour de ventes" ---
$\dfrac{6\,600}{360} \approx 18{,}3$ k€.
--- etape but="Dix jours" ---
$10 \times 18{,}3 = 183$ k€ de plus sur le compte.
--- etape but="Ce que ce n'est pas" ---
Ces $183$ k€ arrivent **une seule fois**. L'an prochain, si les délais ne bougent plus, le compte ne gagnera rien de plus.
:::

:::estompe ref=K14 kp=FIN-102.C3:jours montrer=1 parties=b,c titre="Grandir coûte de l'argent, avec de l'aide"
Un fabricant de tisanes décroche un gros client. Ses délais ne changent pas.
--- etape but="Le BFR d'aujourd'hui" ---
$2\,400 \times \dfrac{72}{360} = 480$ k€.
--- etape but="Le BFR après la hausse" ---
$3\,000 \times \dfrac{72}{360} = 600$ k€.
--- etape but="L'argent à trouver" ---
$600 - 480 = 120$ k€.
:::

:::carte ref=K15 kp=FIN-102.C3:jours titre="203 jours de stock, dans une vraie société"
Une société cotée publie ses délais, et tout le monde peut les lire. Lis celui-ci comme un prêteur : ni panique, ni admiration.
--- apres ---
Un délai se juge avec le **métier**. Livrer vite des milliers d'articles demande du stock, et la société garde près de $9$ % de ses ventes en résultat net. Le même nombre chez un marchand de fruits serait une catastrophe.
:::

:::recap refs=K08,P2 titre="Sans regarder"
:::

## Du résultat à la trésorerie {#S3}

:::predire ref=K16 kp=FIN-102.C3:passage titre="Une charge que personne n'a payée"
L'année d'une imprimerie, réduite à deux nombres. Tout a été encaissé et payé comptant.
--- apres ---
La **dotation** a baissé le résultat, mais personne n'a reçu cet argent. On la remet donc. Résultat net plus dotations : c'est la **capacité d'autofinancement**, l'argent que l'année a produit avant toute variation du BFR.
:::

:::carte ref=K17 kp=FIN-102.C3:passage lire=prop-passage figure=du-benefice-au-compte titre="Sept lignes, de haut en bas"
On part du résultat net. On ajoute les dotations. On retire la hausse du BFR, puis l'investissement. On ajoute les emprunts reçus, on retire les remboursements et les dividendes. Ce qui reste est la variation de la trésorerie. La figure suit Cadrelune en 2024.
:::

:::exemple ref=K18 kp=FIN-102.C3:passage pourquoi_apres=1 titre="Cadrelune en 2024, résolu"
Exemple fictif, en k€ : résultat net $237$, dotations $120$, hausse du BFR $140$, investissement $100$, remboursements $110$, dividendes $45$. Aucun emprunt nouveau.
--- etape but="Ce que l'année a produit" ---
$237 + 120 = 357$.
--- etape but="Ce que l'activité a avalé" ---
$357 - 140 = 217$.
--- etape but="Ce que l'on a décidé" ---
$217 - 100 - 110 - 45 = -38$.
--- etape but="Contrôler sur le bilan" ---
La trésorerie passe de $248$ à $210$ : $-38$. Les deux chemins se rejoignent.
:::

:::classer ref=K19 kp=FIN-102.C3:passage titre="Plus, moins, ou déjà compté ?"
Pour chaque ligne, une question : cet argent entre, sort, ou a déjà été compté ?
--- apres ---
Tout ce qui est déjà dans le résultat et déjà payé ne se compte pas une seconde fois : c'est le cas des intérêts.
:::

:::estompe ref=K20 kp=FIN-102.C3:passage montrer=1 parties=b,c titre="Un fabricant de meubles, avec de l'aide"
Même chemin, autre atelier. Garde les signes sous les yeux.
--- etape but="La capacité d'autofinancement" ---
$64 + 36 = 100$ k€.
--- etape but="Après la hausse du BFR" ---
$100 - 45 = 55$ k€.
--- etape but="Après les décisions de l'année" ---
$55 - 80 + 50 - 22 - 10 = -7$ k€.
:::

:::piege ref=K21 kp=FIN-102.C3:passage confiance=oui titre="« Rembourser nous met en perte »"
--- apres ---
Rembourser rend de l'argent reçu plus tôt : ce n'est ni une charge, ni une perte. Mais c'est bien de l'argent qui sort. Une entreprise peut gagner sa vie et manquer de quoi payer ses échéances.
:::

:::carte ref=K22 kp=FIN-102.C3:passage titre="À toi, de haut en bas"
Tout y est, sans aide cette fois. Lis bien le sens du BFR avant d'écrire son signe.
:::

:::recap refs=K22,P3 titre="Sans regarder"
:::

## Deux chemins vers le même nombre {#S4}

:::predire ref=K23 kp=FIN-102.C3:tresorerie-nette titre="L'argent qui reste pour faire tourner"
Une entreprise a payé ses murs et ses machines avec de l'argent long. Il en reste un peu. Est-ce assez ?
--- apres ---
Ce qui reste d'argent long une fois les immobilisations payées s'appelle le **fonds de roulement**. S'il ne couvre pas le BFR, c'est la banque qui bouche le trou, avec un découvert.
:::

:::carte ref=K24 kp=FIN-102.C3:tresorerie-nette lire=def-fr titre="Le fonds de roulement"
$$\begin{aligned}& \text{fonds de roulement} \\ & = \text{capitaux propres} + \text{emprunts} \\ & \quad - \text{immobilisations}\end{aligned}$$
Les deux premiers sont de l'argent patient. Les immobilisations sont ce qui ne redeviendra pas de l'argent avant longtemps. La différence sert à l'activité de tous les jours.
:::

:::estompe ref=K25 kp=FIN-102.C3:tresorerie-nette montrer=1 titre="Pourquoi les deux chemins se rejoignent"
On range autrement les postes d'un même bilan, et la trésorerie apparaît.
--- etape but="Le BFR" ---
Stock et créances, moins les dettes d'exploitation : $2\,110 - 1\,012 = 1\,098$ k€.
--- etape but="Le fonds de roulement" ---
L'argent long, moins les immobilisations : $1\,378 + 800 - 1\,140 = 1\,038$ k€.
--- etape but="L'un moins l'autre" ---
$1\,038 - 1\,098 = -60$ k€. La banque moins le découvert : $20 - 80 = -60$ k€. C'est la **trésorerie nette**, par deux chemins.
:::

:::manipuler modele=fonction famille=affine ref=K26 kp=FIN-102.C3:tresorerie-nette titre="Sortir du découvert sans emprunter" m=20 p=-300 x=0 x_min=0 x_max=40 x_pas=5 y_min=-600 y_max=600 nom_x="jours gagnés" nom_y="trésorerie" unite_x=jours unite_y=k€ masquer=racines nom_zero="trésorerie nulle à" sans=formule
Au départ, la trésorerie nette est loin sous zéro. Gagne des jours de BFR, cinq à la fois, et regarde-la remonter.
--- apres ---
Chaque jour gagné rend $20$ k€. Relancer les clients et alléger le stock a le même effet qu'un emprunt, sans intérêts et sans échéance.
:::

:::fichier nom=bilans.csv ref=K27 kp=FIN-102.C3:bfr titre="Trois bilans de Cadrelune" corrige=comptes-cadrelune.xlsx
Exemple fictif, en k€. Ouvre les trois bilans dans ton tableur. Ajoute une ligne « BFR » : stocks, plus créances, moins les deux dettes d'exploitation. Recopie la formule sur les trois années, puis compare la première et la dernière.
--- apres ---
Pendant ce temps, les ventes ont monté de $37{,}5$ % et le BFR de $83$ % : il a grossi bien plus vite que l'activité. C'est là qu'est passé l'argent.
:::

:::carte ref=K28 kp=FIN-102.C3:dette-nette lire=def-dette-nette titre="Ce que l'on doit vraiment aux banques"
La **dette nette** : emprunts **plus** découvert **moins** l'argent en banque. Une entreprise qui doit $500$ et garde $200$ sur son compte ne pèse pas comme une entreprise qui doit $500$ et n'a rien.
:::

:::piege ref=K29 kp=FIN-102.C3:dette-nette confiance=oui titre="Des années ou des fois ?"
Deux rapports se ressemblent et ne répondent pas à la même question.
--- apres ---
Dette nette divisée par l'EBE : un nombre de **fois**, pour comparer. Dette nette divisée par la capacité d'autofinancement : des **années**, si tout l'argent produit servait à rembourser. Entre les deux, il y a les intérêts et l'impôt, qu'il faut payer d'abord.
:::

:::travail duree=30 titre="Pourquoi Cadrelune gagne de l'argent et n'en a plus"
Écris une page pour la directrice, avec les comptes que tu viens d'ouvrir. Elle n'aime pas les tableaux : elle veut comprendre, puis décider.
--- grille ---
- La variation de trésorerie de 2025 est retrouvée au millier d'euros près.
- Les trois plus grosses causes sont classées, chacune avec son montant.
- Une cause est dite volontaire, une autre subie.
- Une action est proposée, avec les euros qu'elle rendrait.
- Le texte fait moins de 200 mots.
--- apres ---
Garde cette page : trois nombres, une explication, une action. Elle te servira d'exemple le jour où l'on te demandera ce que tu sais faire.
:::

:::recap refs=K28,P4 titre="Sans regarder"
:::

## Comme en entretien {#S5}

:::carte ref=K30 kp=FIN-102.C3:decalage titre="Une vente à crédit, trois effets"
Une question classique pour un débutant. Suis l'opération dans le résultat, puis sur le compte, puis dans le bilan.
:::

:::carte ref=K31 kp=FIN-102.C3:jours titre="Combien coûte la croissance ?"
De bonnes nouvelles : les ventes s'envolent. Calcule ce qu'il faut trouver avant d'en profiter.
:::

:::carte ref=K32 kp=FIN-102.C3:bfr titre="Un BFR négatif"
Certains commerces sont payés avant de payer. C'est très confortable, jusqu'au jour où l'activité ralentit.
:::

:::carte ref=K33 kp=FIN-102.C3:tresorerie-nette confiance=oui titre="Un client paie le dernier soir"
Une seule opération, trois nombres à suivre. L'un d'eux ne bouge pas.
:::

:::carte ref=K34 kp=FIN-102.C3:passage titre="En perte, et plus riche en caisse"
Plusieurs réponses sont justes. Pour chacune, demande-toi si de l'argent entre, ou sort moins.
:::
