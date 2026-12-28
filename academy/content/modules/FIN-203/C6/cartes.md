## Compter en repas {#S1}

:::mission ref=K01 kp=FIN-203.C6:point-mort retour=S5 titre="« C'est sûr », dit la présidente"
Marmitelle, une association fictive, paie des repas à des étudiants. On lui lègue $100\,000$ €, à utiliser dans dix ans. La présidente a choisi : « $3{,}2$ %, et c'est sûr. » Tu tiens la caisse depuis lundi, et le conseil vote ce soir. Regarde l'autre titre avant de lever la main.
--- apres ---
Un taux « en plus de l'inflation » ne se compare pas tel quel à un taux ordinaire. Cherche l'inflation qui rend les deux titres égaux, puis dis si tu en attends plus ou moins.
:::

:::predire ref=K02 kp=FIN-203.C6:taux-reel confiance=oui titre="Combien de repas ?"
Marmitelle ne distribue pas des euros. Elle distribue des repas. Laisse donc le legs de côté, prends $100$ €, et compte en plateaux.
--- apres ---
Tes euros ont pris $5$ %. Tes repas, presque rien, et même un peu moins que la différence des deux taux. D'où sort ce « un peu moins » ? Refais le compte, plateau par plateau.
:::

:::estompe ref=K03 kp=FIN-203.C6:taux-reel montrer=1 parties=b,c titre="Compte les plateaux"
Deux dates, deux prix, une seule question : combien de plateaux sur la table ? Le premier jour est déjà fait.
--- etape but="Compter au départ" ---
$100 / 8 = 12{,}5$ repas.
--- etape but="Compter un an plus tard, au nouveau prix" ---
$\dfrac{100 \times 1{,}05}{8 \times 1{,}04} = \dfrac{105}{8{,}32} \approx 12{,}62$ repas.
--- etape but="Comparer les plateaux, pas les euros" ---
$\dfrac{12{,}62}{12{,}5} = \dfrac{1{,}05}{1{,}04}$ : le nombre de repas a pris $0{,}96$ %. Les $100$ € et les $8$ € ont disparu du calcul.
:::

:::carte ref=K04/1 kp=FIN-203.C6:taux-reel lire=def-reel figure=euros-repas titre="Nominal, réel"
Le taux **nominal** $i$ compte des euros. Le taux **réel** compte ce qu'ils achètent. Avec une **inflation** $\pi$, la hausse des prix sur un an :
$$1 + r_{\text{réel}} = \dfrac{1+i}{1+\pi}$$
C'est la **relation de Fisher**. De tête, $i - \pi$ donne l'ordre de grandeur.
:::

:::piege ref=K05 kp=FIN-203.C6:taux-reel confiance=oui titre="Un pays où tout flambe"
Pour de petits taux, la soustraction tombe presque juste, et tout le monde s'en sert. Un ami rentre d'un pays où les guichets affichent des taux à deux chiffres. Est-ce qu'elle tient encore ?
--- apres ---
L'avance se compte en euros de fin d'année, et ils achètent moins. D'où cette autre écriture : $r_{\text{réel}} = \dfrac{i - \pi}{1 + \pi}$. À $2$ % d'inflation, diviser ne change presque rien. À $60$ %, cela change tout.
:::

:::pont ref=K06 kp=FIN-203.C6:taux-reel domaine=physique titre="La règle qui s'étire"
Compter avec une monnaie dont la valeur bouge, c'est mesurer avec une règle qui chauffe. L'objet grandit. L'unité aussi.
--- apres ---
Seul le **rapport** se lit. Un euro est une règle qui s'étire : chaque année, il en faut un peu plus pour le même plateau.
:::

:::classer ref=K07 kp=FIN-203.C6:taux-reel titre="Plus de choses, ou moins ?"
Quatre placements, quatre hausses de prix. Fie-toi à ton œil d'abord, et ne calcule que s'il hésite.
--- apres ---
$4$ % peut appauvrir, $0$ % peut enrichir. Un taux affiché seul ne dit donc pas si l'on a gagné. La présidente, elle, a cité un taux affiché seul.
:::

:::recap refs=P1,K04/2 kp=FIN-203.C6:taux-reel titre="Sans regarder"
:::

## L'inflation qui met tout le monde d'accord {#S2}

:::predire ref=K08 kp=FIN-203.C6:point-mort confiance=oui titre="Tom a-t-il de la chance ?"
Deux amis placent la même somme, chacun dans un titre d'État. Inès a pris un taux écrit d'avance. Tom a pris un taux qui court derrière les prix. Puis l'inflation surprend tout le monde.
--- apres ---
La surprise n'a rien donné à Tom : elle a pris à Inès. Pourquoi, alors, choisir le titre d'Inès ? Parce que, certaines années, il paie mieux. Lesquelles ?
:::

:::manipuler ref=K09 kp=FIN-203.C6:point-mort modele=fonction famille=affine m=1.007 p=0.7 x=0 x_min=0 x_max=5 x_pas=0.1 niveau=2.6 nom_x="inflation par an" nom_y="rendement de Tom" unite_x=% unite_y=% sans=racines,formule masquer=antecedent titre="Cherche l'égalité"
En hauteur, ce que le titre de Tom rapporte en euros. La ligne pointillée, c'est Inès et ses $2{,}6$ %. Fais monter l'inflation jusqu'à ce que les deux amis gagnent autant.
--- apres ---
À gauche de ce point, Inès repart avec plus d'euros. À droite, c'est Tom. Une question sans réponse, « combien sera l'inflation ? », devient une question plus douce : « de quel côté tombera-t-elle ? »
:::

:::carte ref=K10/1 kp=FIN-203.C6:point-mort lire=def-point-mort titre="Le point mort"
Le **point mort d'inflation** met à égalité, en euros, un titre fixe et un titre indexé sur les prix, du même emprunteur et de même durée :
$$1 + \pi = \dfrac{1 + i}{1 + r_{\text{réel}}}$$
Si l'inflation moyenne le dépasse, l'indexé laisse plus d'euros. Sinon, c'est le fixe.
:::

:::estompe ref=K11 kp=FIN-203.C6:point-mort montrer=1 parties=b,c titre="Cinq ans plus tard"
Ici, le point mort est de $1{,}036 / 1{,}014 - 1 \approx 2{,}2$ %. Avec $3$ % d'inflation, on sait donc déjà qui arrive devant. De combien ?
--- etape but="Le taux de l'indexé, en euros" ---
$1{,}014 \times 1{,}03 = 1{,}0444$, donc $4{,}44$ % par an.
--- etape but="Cinq années qui se composent" ---
$1\,000 \times 1{,}0444^5 \approx 1\,243$ €.
--- etape but="Comparer au fixe" ---
$1\,000 \times 1{,}036^5 \approx 1\,193$ €. L'écart est d'environ $49$ €.
--- apres ---
Moins d'un point par an, et $49$ € au bout de cinq ans. Le seuil dit qui gagne, la durée dit de combien. Reste la question que tout le monde pose ensuite : « et le marché, il prévoit quoi ? »
:::

:::piege ref=K12 kp=FIN-203.C6:point-mort confiance=oui titre="« Le marché prévoit »"
Tu ouvres le journal du matin. Le nombre que tu viens d'apprendre à calculer est à la une, et il s'est changé en prophétie.
--- apres ---
Le point mort **contient** l'inflation attendue, mélangée à des primes. Personne ne lit directement la part de chacune. Il reste un seuil, exact pour comparer deux titres, et bien imparfait pour prédire.
:::

:::classer ref=K13 kp=FIN-203.C6:point-mort titre="Qui a payé la surprise ?"
Une inflation attendue est déjà comptée dans les taux. Ce qui déplace l'argent, c'est la surprise. Pour chacun, dis ce qu'elle lui fait.
--- apres ---
Aucun chèque signé, et du pouvoir d'achat a changé de mains : du prêteur vers l'emprunteur. Le titre indexé échappe à ce transfert. Comment s'y prend-il, concrètement, pour courir derrière les prix ?
:::

:::recap refs=P2,K10/2 kp=FIN-203.C6:point-mort titre="Sans regarder"
:::

## Une dette qui suit les prix {#S3}

:::predire ref=K14 kp=FIN-203.C6:indexee confiance=oui titre="Où est passée l'inflation ?"
On a dit « en plus de l'inflation » sans demander comment. Ouvre l'enveloppe de la première année, et compte.
--- apres ---
Les $20$ € ne sont pas perdus. Ils sont entrés dans la dette : l'État ne doit plus $1\,000$ €, il doit $1\,020$ €. C'est tout le mécanisme.
:::

:::carte ref=K15/1 kp=FIN-203.C6:indexee lire=def-indexee figure=capital-indexe titre="Le capital grandit, le taux reste"
Une **obligation indexée sur l'inflation** a un taux de coupon fixe et **réel**. Son **coefficient d'indexation** dit par combien les prix ont été multipliés depuis l'émission.
- Capital indexé = nominal × coefficient.
- Coupon = taux × capital indexé.
- À la fin, l'État rend le capital indexé.
:::

:::exemple ref=K16 kp=FIN-203.C6:indexee pourquoi_apres=2 titre="Trois ans, ligne par ligne"
Exemple fictif. Nominal $1\,000$ €, coupon $1$ %. Les coefficients relevés à la fin de chaque année sont $1{,}020$ ; $1{,}045$ ; $1{,}060$.
--- etape but="Remettre le capital au niveau des prix" ---
$1\,000 \times 1{,}020 = 1\,020$ €, puis $1\,000 \times 1{,}045 = 1\,045$ €, puis $1\,060$ €.
--- etape but="Appliquer le même taux à chaque capital" ---
$1$ % de $1\,020$ : $10{,}20$ €. Puis $10{,}45$ €, puis $10{,}60$ €.
--- etape but="Rendre le capital, le dernier jour" ---
$1\,060 + 10{,}60 = 1\,070{,}60$ €.
:::

:::estompe ref=K17 kp=FIN-203.C6:indexee montrer=1 parties=b,c titre="À toi, sur dix mille"
Autre titre, autres prix. La première ligne est remplie ; les deux suivantes sont pour toi.
--- etape but="Première année" ---
Capital : $10\,000 \times 1{,}03 = 10\,300$ €. Coupon : $0{,}8$ % de $10\,300$, soit $82{,}40$ €.
--- etape but="Deuxième année" ---
Capital : $10\,000 \times 1{,}05 = 10\,500$ €. Coupon : $84$ €.
--- etape but="Le dernier jour, tout ensemble" ---
$10\,500 + 84 = 10\,584$ €.
--- apres ---
Des coupons minuscules, puis un gros versement final. Ce titre garde l'inflation pour la fin : très bien pour qui attend dix ans, décevant pour qui vit de ses coupons.
:::

:::piege ref=K18 kp=FIN-203.C6:indexee confiance=oui titre="Et si les prix reculent ?"
L'État français émet des obligations indexées, les **OATi**. Le coefficient de celle-ci est passé sous $1$. Rare, mais prévu dans le contrat.
--- apres ---
On appelle cela un remboursement **au pair**, au minimum. Le plancher protège le capital à l'échéance, pas les coupons. C'est une clause des OATi : pour un autre emprunteur, lis son contrat.
:::

:::carte ref=K19 kp=FIN-203.C6:indexee titre="Sûr, mais de quoi ?"
Inès et Tom reviennent, dix ans plus tard, devant la même cantine. L'un détenait un nombre d'euros écrit d'avance. L'autre, un nombre de repas. Les prix ont couru plus vite que prévu.
--- apres ---
Avec des prix immobiles, Inès aurait eu $129$ repas ; ici, $87$. Tom, lui, en a $107$ dans les deux cas. Tous deux avaient un titre « sûr ». Relis maintenant la phrase de la présidente.
:::

:::piege ref=K20 kp=FIN-203.C6:indexee confiance=oui titre="Deux paniers"
Une OATi suit les prix à la consommation en France, hors tabac. Une **OAT€i** suit ceux de la zone euro, hors tabac. Ni l'une ni l'autre ne connaît le prix de tes plateaux.
--- apres ---
Le titre a tenu sa promesse. Le repas n'en avait fait aucune. « Sûr en repas » était donc un peu trop beau : dis plutôt **sûr en panier de l'indice**, et vérifie que ton panier lui ressemble.
:::

:::recap refs=P3,K15/2 kp=FIN-203.C6:indexee titre="Sans regarder"
:::

## Un coupon qui change d'avis {#S4}

:::predire ref=K21 kp=FIN-203.C6:variable confiance=oui titre="Un mauvais après-midi"
Il existe une autre façon de ne pas s'enfermer dans un vieux taux : le relire régulièrement. Compare deux titres, le jour où tout monte.
--- apres ---
Même échéance, et neuf fois moins de perte. La date de remboursement ne dit donc pas tout. Demande plutôt : **quand ce titre relit-il son taux ?**
:::

:::carte ref=K22/1 kp=FIN-203.C6:variable lire=def-variable figure=lecture-paiement titre="Lu au début, payé à la fin"
Une **obligation à taux variable** paie une **référence**, plus une **marge** fixe. La référence est un taux du moment, comme l'**Euribor** : celui de prêts courts, d'un an au plus, entre banques de la zone euro. Ici, on la **lit au début** de chaque période et on la **paie à la fin**.
:::

:::estompe ref=K23 kp=FIN-203.C6:variable montrer=0 titre="Commence par la fin"
Combien vaut un titre dont on ignore presque tous les coupons ? La question semble sans réponse. Pars du dernier jour, et recule.
--- etape but="La dernière année, à 4 %" ---
$\dfrac{100 + 4}{1{,}04} = 100$ €.
--- etape but="La même, à 7 %" ---
$\dfrac{100 + 7}{1{,}07} = 100$ €. Le taux est en haut et en bas : il s'efface.
--- etape but="Un an plus tôt" ---
Dans un an, $2$ € de coupon et un titre qui vaudra $100$ €, à $4$ % comme à $7$ % : $\dfrac{100 + 2}{1{,}02} = 100$ €.
--- apres ---
Sans risque de défaut, un titre qui paie juste la référence revient à $100$ € **chaque jour de fixation**. Entre deux dates, un seul coupon peut être en retard. Voilà d'où venait la petite perte de tout à l'heure.
:::

:::carte ref=K24 kp=FIN-203.C6:variable titre="Qui a le plus à perdre ?"
Quatre titres, une seule mauvaise nouvelle. Pas de calcul : classe-les à l'œil, puis vérifie que ta raison vaut pour les quatre.
:::

:::piege ref=K25 kp=FIN-203.C6:marge confiance=oui titre="Variable, donc tranquille ?"
Un trésorier a retenu la leçon : « un taux variable revient toujours à $100$ € ». Il en a rempli son coffre. Ce matin, c'est jour de fixation, et il ouvre le journal.
--- apres ---
La règle des $100$ € supposait un emprunteur sans risque. Le coupon relit les taux ; il ne relit pas la réputation de celui qui paie. Un des deux morceaux du coupon est resté bloqué au premier jour.
:::

:::carte ref=K26/1 kp=FIN-203.C6:marge lire=def-marge figure=deux-morceaux titre="Un morceau relu, un morceau gravé"
La **marge** paie le risque de n'être pas remboursé : c'est une **prime de crédit**. Le contrat la fixe à l'émission. Si le marché en exige plus ensuite, le prix passe sous $100$ € : de l'écart entre les deux marges, multiplié par la valeur d'$1$ € par an jusqu'à l'échéance.
:::

:::estompe ref=K27 kp=FIN-203.C6:marge montrer=1 parties=b,c titre="Quatre ans de trop peu"
Aucune valeur d'$1$ € par an n'est donnée ici. Construis-la, versement par versement.
--- etape but="Le manque de chaque année" ---
$1{,}7 - 0{,}5 = 1{,}20$ € pour $100$ € de nominal.
--- etape but="Le ramener à aujourd'hui, au taux exigé" ---
$2{,}3 + 1{,}7 = 4$ %. Alors $\dfrac{1{,}2}{1{,}04} + \dfrac{1{,}2}{1{,}04^2} + \dfrac{1{,}2}{1{,}04^3} + \dfrac{1{,}2}{1{,}04^4} \approx 4{,}36$ €.
--- etape but="Le retirer de cent" ---
$100 - 4{,}36 = 95{,}64$ €.
--- apres ---
Un titre relu tous les ans, et plus de $4$ € de perte. Pour les taux, il vit d'une fixation à l'autre. Pour la marge, il vit jusqu'à l'échéance, comme un titre fixe.
:::

:::classer ref=K28 kp=FIN-203.C6:variable titre="Trois caractères"
Fixe, indexée, variable : trois façons de promettre. Quatre détenteurs parlent. Qui tient quel titre ?
--- apres ---
Les prix et les taux montent souvent ensemble, et l'on confond vite les deux derniers. Mais rien ne les lie par contrat : le variable suit un **taux**, l'indexée suit des **prix**.
:::

:::recap refs=P4,P5,K22/2 kp=FIN-203.C6:marge titre="Sans regarder"
:::

## Comme en entretien {#S5}

:::carte ref=K29 kp=FIN-203.C6:taux-reel titre="À toi : que reste-t-il ?"
« L'épargne rapporte, l'impôt prélève, les prix montent. Que reste-t-il ? » Le recruteur attend un nombre, puis deux phrases à voix haute.
:::

:::carte ref=K30 kp=FIN-203.C6:taux-reel titre="À toi : le client content"
« Mon client est ravi : quatre ans sans une seule baisse. » Les prix, eux, sont ceux de la vraie vie. Dis ce que ce relevé ne montre pas.
:::

:::carte ref=K31 kp=FIN-203.C6:indexee titre="À toi : protégé, et en baisse"
« On m'a vendu un titre qui protège de l'inflation. Il n'y a jamais eu autant d'inflation, et il baisse ! » Le client est furieux. Il a raison sur les faits.
:::

:::piege ref=K32 kp=FIN-203.C6:variable confiance=oui titre="Cinq ans, un point"
« Un titre à cinq ans. Les taux prennent un point. Combien perd-il ? » Tout le monde sort la même réponse en trois secondes. Relis l'énoncé avant.
--- apres ---
Pour une obligation fixe, on demande combien de temps il reste. Pour une variable, combien de temps avant la prochaine lecture. Un mot dans l'énoncé, et la perte est divisée par plus de quatre.
:::

:::carte ref=K33 kp=FIN-203.C6:point-mort titre="À toi : devant le conseil"
Vingt heures. La présidente a parlé, la salle hoche la tête, et l'on se tourne vers toi. Il te faut un seuil, puis une phrase.
:::
