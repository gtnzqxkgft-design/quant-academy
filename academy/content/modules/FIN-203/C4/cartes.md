## Prudent, vraiment ? {#S1}

:::mission ref=K01 kp=FIN-203.C4:duration-cible retour=S5 titre="Le miroir de dix millions"
Un observatoire attend son nouveau miroir. Le jour de la livraison, il faudra $10$ M€, pas $9{,}7$. L'argent est là, mais aucun titre ne tombe à la bonne date. Réponds au jugé, puis indique ta confiance.
--- apres ---
$62{,}5$ % à $2$ ans, soit $5{,}391$ M€, et $3{,}235$ M€ à $10$ ans. Dans cinq ans, en M€ :

| Taux | Tout à $2$ ans | Moitié-moitié | Ce mélange |
|---|---|---|---|
| $2$ % | $9{,}71$ | $10{,}11$ | $10{,}007$ |
| $4$ % | $10{,}29$ | $9{,}91$ | $10{,}007$ |

Le plus sûr n'était pas le plus court. Tous ces titres étaient sûrs d'être remboursés : au chapitre suivant, ils ne le seront plus.
:::

:::predire ref=K02 kp=FIN-203.C4:deux-risques confiance=oui titre="Deux ans, c'est prudent"
Le trésorier choisit le titre le plus court : « Il est garanti par l'État et remboursé vite. » Pour l'instant, le taux est le même pour toutes les durées. On ignore les frais et l'impôt.
--- apres ---
Le titre tient **sa** promesse. Pas la tienne. Après deux ans, l'argent est rendu, et il faut le replacer au taux du moment. Un titre sans risque peut donc faire courir un risque : tout dépend de la date où tu en as besoin.
:::

:::estompe ref=K03 kp=FIN-203.C4:deux-risques montrer=1 parties=b,c titre="Combien manquera-t-il ?"
Mets un chiffre sur le danger. Le titre est acheté ; le taux bouge le lendemain.
--- etape but="Les deux premières années" ---
$8{,}626 \times 1{,}03^2 = 9{,}15$ M€. Le nouveau taux n'y change rien.
--- etape but="Si le taux est tombé à 2 %" ---
$9{,}151 \times 1{,}02^3 = 9{,}71$ M€ : il manque $0{,}29$.
--- etape but="S'il est monté à 4 %" ---
$9{,}151 \times 1{,}04^3 = 10{,}29$ M€ : il en reste $0{,}29$.
:::

:::exemple ref=K04 kp=FIN-203.C4:deux-risques pourquoi_apres=2 titre="Alors, tout à dix ans ?"
Le trésorier change d'avis : $8{,}626$ M€ sur le titre à $10$ ans, qui versera $11{,}593$ M€. Plus rien à replacer avant la facture. Mais le taux passe à $4$ %.
--- etape but="Voir ce qu'il faudra faire le jour J" ---
Dans $5$ ans, le titre n'est pas remboursé. Il faut le vendre.
--- etape but="Se mettre à la place de l'acheteur" ---
Il paie $\dfrac{11{,}593}{1{,}04^5} = 9{,}53$ M€.
--- etape but="Comparer à la facture" ---
$10 - 9{,}53 = 0{,}47$ M€ manquent. Cette fois, c'est la **hausse** qui fait mal.
:::

:::carte ref=K05 kp=FIN-203.C4:deux-risques lire=def-deux-risques figure=horizon titre="Trop tôt, ou trop tard"
Titre trop court : l'argent revient avant la date, il faut le **replacer**. C'est le **risque de réinvestissement** ; on craint une baisse. Titre trop long : il faut le **vendre** avant sa fin. C'est le **risque de prix** ; on craint une hausse. Calcule un prix de vente.
:::

:::classer ref=K06 kp=FIN-203.C4:deux-risques titre="Qui a peur de quoi ?"
Quatre promesses, quatre placements. Pour chacun, compare deux dates : celle où l'argent revient, celle où il est dû.
--- apres ---
Regarde la mutuelle : son titre finit pile le bon jour, et pourtant elle a peur d'une baisse. Garde ce cas en tête, il reviendra.
:::

:::piege ref=K07 kp=FIN-203.C4:duration-cible confiance=oui titre="Neuf pour cent de perte en une nuit"
Imagine qu'un titre à la bonne date existe. Il a pourtant l'air de couler dès le lendemain de l'achat.
--- apres ---
Un placement se juge **face à la promesse** qu'il doit tenir. Les deux ont baissé ensemble, et l'argent arrivera le bon jour. Reste un ennui : personne ne vend de titre à $5$ ans ce matin. Il va falloir en **fabriquer** un.
:::

:::recap refs=K05,P1 kp=FIN-203.C4:deux-risques titre="Sans regarder"
:::

## Fabriquer le titre manquant {#S2}

:::predire ref=K08 kp=FIN-203.C4:duration-cible titre="Un manque contre un surplus"
Le titre court craint la baisse, le titre long craint la hausse. Leurs peurs sont opposées. Et si on les mettait dans la même caisse ?
--- apres ---
Comme sur une balançoire : celui qui est assis loin doit être le plus léger. Il reste à trouver le poids exact.
:::

:::manipuler modele=fonction famille=affine ref=K09 kp=FIN-203.C4:duration-cible titre="Trouver l'équilibre" m=-0.05 p=8 x=0 x_min=0 x_max=100 x_pas=2.5 niveau=5 nom_x="part à 3 ans" nom_y="échéance moyenne" unite_x=% unite_y=ans sans=racines,formule masquer=antecedent
Sur l'écran, des titres à $3$ et à $8$ ans, et une somme due dans $5$ ans. Fais glisser l'argent d'un titre à l'autre. La ligne pointillée est la date visée.
--- apres ---
Tu peux te passer du curseur : écart du titre long à la date, divisé par l'écart entre les deux titres. Ici, $\dfrac{8 - 5}{8 - 3} = 60$ %.
:::

:::carte ref=K10 kp=FIN-203.C4:duration-cible lire=def-immunise figure=balance titre="Immuniser une promesse"
Deux conditions. **Un** : le portefeuille vaut aujourd'hui ce que vaut la promesse. **Deux** : sa duration est égale à la date de la promesse. Un titre sans coupon à $5$ ans a une duration de $5$ ans : ta moyenne des échéances était une duration.
:::

:::exemple ref=K11 kp=FIN-203.C4:duration-cible pourquoi_apres=2 titre="Une coupole pour dans quatre ans"
Exemple fictif : $6$ M€ dus dans $4$ ans, taux $2$ %, titres sans coupon à $2$ et à $12$ ans.
--- etape but="Première condition : la somme" ---
$\dfrac{6}{1{,}02^4} = 5{,}543$ M€ aujourd'hui.
--- etape but="Seconde condition : la date" ---
$\dfrac{12 - 4}{12 - 2} = 80$ % à $2$ ans, donc $20$ % à $12$ ans.
--- etape but="Passer l'ordre, en euros" ---
$4{,}434$ M€ à $2$ ans et $1{,}109$ M€ à $12$ ans.
:::

:::estompe ref=K12 kp=FIN-203.C4:duration-cible montrer=1 parties=b,c titre="L'antenne, à toi"
Une facture plus lourde, plus lointaine. Mêmes deux conditions, dans le même ordre.
--- etape but="Ce que vaut la promesse aujourd'hui" ---
$\dfrac{16}{1{,}035^6} = 13{,}02$ M€.
--- etape but="La part à 3 ans" ---
$\dfrac{15 - 6}{15 - 3} = 75$ %.
--- etape but="Le montant à 3 ans" ---
$0{,}75 \times 13{,}016 = 9{,}76$ M€.
:::

:::manipuler modele=secante ref=K13 kp=FIN-203.C4:duration-cible titre="Au fond de la vallée" f="8.626088*(0.625*1.03^2/(1+x/100)^2+0.375*1.03^10/(1+x/100)^10)*(1+x/100)^5" a=3 h=2 h_crans=-2,-1,-0.5,-0.1,0.1,0.5,1,2 x_min=0 x_max=6 y_min=9.9 y_max=10.2 sans=formule masquer=derivee nom_x="taux en %" nom_y="dans 5 ans, en M€"
Voici la caisse de la fondation dans $5$ ans, avec le mélange réglé. Rapproche le second point du premier, à gauche puis à droite. Que devient la pente ?
--- apres ---
Pente nulle : une petite variation du taux ne change presque rien. Et la courbe remonte des **deux** côtés. La fondation a posé sa caisse au fond d'une vallée. Pourquoi là, précisément ? La réponse tient en trois lignes.
:::

:::estompe ref=K14 kp=FIN-203.C4:duration-cible montrer=1 parties=b,c titre="Pourquoi la duration, et pas autre chose"
La valeur d'aujourd'hui baisse quand le taux monte, mais elle rapporte ensuite davantage. Cherche où les deux effets se compensent.
--- etape but="Dériver le placement" ---
$(1 + y)^h$ a pour dérivée $h(1 + y)^{h-1}$.
--- etape but="Dériver la valeur d'aujourd'hui" ---
$A' = -\dfrac{D_{Mac}}{1 + y}\,A$ : c'est la duration modifiée.
--- etape but="Additionner" ---
$V' = A(1 + y)^{h-1}(h - D_{Mac})$. La pente s'annule quand $D_{Mac} = h$.
:::

:::piege ref=K15 kp=FIN-203.C4:duration-cible confiance=oui figure=trois-pentes titre="Une obligation qui finit le bon jour"
Le trésorier revient avec une trouvaille : « Cinq ans, pile la date. Affaire réglée. » Avant de le croire, regarde trois placements que tu connais déjà.
--- apres ---
On règle la **duration**, pas l'échéance. Il manque $27\,000$ € sur dix millions : l'erreur est petite, mais elle grandit avec les coupons et avec la date. Un peu de titre long la corrigerait. Combien ? Tu le calculeras à la fin.
:::

:::recap refs=K09,P2 kp=FIN-203.C4:duration-cible titre="Sans regarder"
:::

## Réglé, jusqu'à demain {#S3}

:::predire ref=K16 kp=FIN-203.C4:derive titre="Le réglage a tenu une nuit"
La fondation a immunisé ses $10$ M€. Le trésorier range le dossier. Le lendemain, le taux monte d'un point.
--- apres ---
Le choc d'hier est absorbé. Mais la duration n'est plus sur $5$ ans : le portefeuille est devenu un peu trop court. Contre le choc de **demain**, la protection a déjà un défaut.
:::

:::estompe ref=K17 kp=FIN-203.C4:derive montrer=1 parties=b,c titre="Remettre l'aiguille au milieu"
Deux titres à parts égales, réglés sur $5$ ans. Les taux font un grand saut.
--- etape but="Ce qu'il reste du titre long" ---
$10 \times \left(\dfrac{1{,}03}{1{,}05}\right)^9 = 8{,}41$ M€.
--- etape but="Dans quel sens échanger" ---
La duration est tombée à $4{,}69$ ans. On vend du court, on achète du long.
--- etape but="Combien" ---
$\dfrac{9{,}81 - 8{,}41}{2} = 0{,}70$ M€ : la moitié de l'écart suffit.
:::

:::predire ref=K18 kp=FIN-203.C4:concentre-reparti confiance=oui titre="Ana contre Basile"
Deux gérants, la même somme, la même duration. Un seul des deux dormira bien.
--- apres ---
À $+1$ point : Basile $-5{,}56$ %, Ana $-5{,}63$ %. À $-1$ point : $+6{,}11$ % contre $+6{,}03$ %. Basile perd moins et gagne plus. D'où vient ce cadeau ?
:::

:::carte ref=K19 kp=FIN-203.C4:concentre-reparti lire=def-concentre-reparti figure=bosse titre="Une bosse, ou deux extrémités"
Portefeuille **concentré** (en anglais *bullet*) : tout à la même date. Portefeuille **réparti aux deux extrémités** (*barbell*) : du court et du long, rien au milieu. À duration égale, le réparti a plus de **convexité**. Vérifie-le par le calcul.
:::

:::pont ref=K20 kp=FIN-203.C4:concentre-reparti domaine=physique titre="L'haltère"
*Barbell* veut dire haltère. Ce n'est pas une image choisie au hasard : le calcul est celui de la mécanique.
--- apres ---
La duration est le **centre de masse** du portefeuille. La convexité mesure en plus son **étalement**. Ana, toute à $6$ ans : $42$. Basile, à $2$ et $10$ ans : $42 + 16 = 58$. Le $16$ que tu viens de trouver, c'est l'inertie de l'haltère.
:::

:::piege ref=K21 kp=FIN-203.C4:concentre-reparti confiance=oui titre="Basile a-t-il trouvé de l'argent gratuit ?"
Même duration, plus de convexité, gagnant des deux côtés. Il propose de tout placer ainsi. Un matin, la courbe des taux bouge de travers.
--- apres ---
Le cadeau supposait que tous les taux bougent **ensemble**. Sans cela, plus rien ne l'assure : Basile a parié, sans le savoir, contre une courbe qui se redresse. Ce mouvement a un nom, et il coûte cher en salle de marché. On y arrive.
:::

:::recap refs=K19,P3 kp=FIN-203.C4:derive titre="Sans regarder"
:::

## Se protéger sans vendre {#S4}

:::predire ref=K22 kp=FIN-203.C4:ratio-dv01 titre="Huit millions sous clé"
Jusqu'ici, tu pouvais acheter et vendre à ton gré. Cette fois, le portefeuille est bloqué, et les taux menacent de monter.
--- apres ---
On ne touche pas au portefeuille : on place **en face** une position qui gagne quand il perd. C'est une **couverture** (en anglais *hedge*). Mais comment vendre un titre que l'on n'a pas ?
:::

:::carte ref=K23 kp=FIN-203.C4:ratio-dv01 lire=def-decouvert titre="Vendre ce qu'on n'a pas"
**Vendre à découvert**, c'est vendre un titre emprunté, puis le racheter pour le rendre. Vendu $98$, racheté $95$ après une hausse des taux : $3$ de gain. Si les taux baissent, on rachète plus cher, et l'on perd. Range les gestes.
:::

:::manipuler modele=fonction famille=affine ref=K24 kp=FIN-203.C4:ratio-dv01 titre="Combien de lots en face ?" m=1.8 p=-126 x=0 x_min=0 x_max=100 x_pas=5 nom_x="lots vendus" nom_y="résultat à +20 pb" unite_y=k€ nom_zero="résultat nul à" sans=formule masquer=racines
Le portefeuille bloqué, plus les lots vendus à découvert, après une hausse de $20$ points de base (pb). À gauche, aucun lot : la perte est entière. Ajoute des lots. Et regarde aussi ce qui arrive quand tu en vends **trop**.
--- apres ---
Après le point d'équilibre, tu gagnes quand les taux montent. Ce n'est plus une protection : tu paries sur la hausse, et une baisse te fera perdre.
:::

:::carte ref=K25 kp=FIN-203.C4:ratio-dv01 lire=prop-ratio titre="La règle du nombre de lots"
Les deux côtés doivent perdre et gagner **autant d'euros pour un point de base**. Cette perte s'appelle le DV01 : duration modifiée × valeur × $0{,}0001$. Nombre de lots : DV01 du portefeuille, divisé par DV01 d'un lot.
:::

:::exemple ref=K26 kp=FIN-203.C4:ratio-dv01 pourquoi_apres=3 titre="Les huit millions, couverts"
Portefeuille : $8$ M€, duration modifiée $6$. En face : des lots de $100\,000$ €, duration modifiée $8$.
--- etape but="Le DV01 du portefeuille" ---
$6 \times 8\,000\,000 \times 0{,}0001 = 4\,800$ €.
--- etape but="Le DV01 d'un lot" ---
$8 \times 100\,000 \times 0{,}0001 = 80$ €.
--- etape but="Diviser" ---
$4\,800 / 80 = 60$ lots, soit $6$ M€ vendus.
--- etape but="Contrôler avec un choc de +20 pb" ---
Portefeuille $-96\,000$ €, couverture $+96\,000$ €. Total : $0$.
:::

:::estompe ref=K27 kp=FIN-203.C4:ratio-dv01 montrer=1 parties=b,c titre="Douze millions, à toi"
Le premier DV01 est donné. Continue, puis demande-toi si le nombre de lots est plausible.
--- etape but="Le DV01 du portefeuille" ---
$4{,}5 \times 12\,000\,000 \times 0{,}0001 = 5\,400$ €.
--- etape but="Le DV01 d'un lot" ---
$7{,}5 \times 100\,000 \times 0{,}0001 = 75$ €.
--- etape but="Le nombre de lots" ---
$5\,400 / 75 = 72$ lots, soit $7{,}2$ M€ en face de $12$.
:::

:::piege ref=K28 kp=FIN-203.C4:ratio-dv01 titre="La note du stagiaire"
La note part au directeur dans dix minutes. Relis-la : une ligne va coûter cher.
--- apres ---
Euro pour euro, le stagiaire a vendu trente lots de trop. Il croyait se protéger d'une hausse ; il a surtout parié contre la baisse. Une couverture juste n'a plus d'avis sur les taux.
:::

:::predire ref=K29 kp=FIN-203.C4:pentification confiance=oui titre="Le matin où la couverture n'a pas couvert"
Bon nombre de lots, DV01 total nul, contrôle réussi. Tout a été fait selon la règle.
--- apres ---
$96\,000$ € envolés avec un risque affiché de **zéro**. Le calcul était juste, l'hypothèse ne l'était pas : le court et le long n'ont pas bougé d'autant. C'est le mouvement de travers qui avait déjà piégé Basile.
:::

:::carte ref=K30 kp=FIN-203.C4:pentification lire=def-pentification figure=deux-chocs titre="La courbe se pentifie"
La courbe se **pentifie** quand les taux longs montent plus que les courts. L'inverse s'appelle un **aplatissement**. Pour chaque côté, multiplie son DV01 par **son** mouvement de taux, puis additionne.
:::

:::recap refs=K25,P4 kp=FIN-203.C4:ratio-dv01 titre="Sans regarder"
:::

## Comme en entretien {#S5}

:::carte ref=K31 kp=FIN-203.C4:duration-cible titre="« Vous avez deux minutes et une calculatrice »"
Annonce ton plan avant de calculer : la somme d'abord, la date ensuite.
:::

:::piege ref=K32 kp=FIN-203.C4:duration-cible titre="« Et si vous visiez juste ? »"
Le recruteur ressort l'obligation du trésorier, celle à qui il manquait $27\,000$ €.
:::

:::estompe ref=K33 kp=FIN-203.C4:pentification montrer=1 parties=b,c titre="« Couvrez-moi cela »"
Deux risques sur la table. Ne les mélange pas.
--- etape but="Le risque à 5 ans" ---
$3\,000 / 50 = 60$ lots.
--- etape but="Le risque à 10 ans" ---
$5\,600 / 80 = 70$ lots.
--- etape but="Répondre à l'offre d'un seul instrument" ---
Avec un seul taux en face, on n'est protégé que si les deux bougent d'autant.
:::

:::piege ref=K34 kp=FIN-203.C4:concentre-reparti titre="« Alors, pourquoi pas toujours ? »"
Le recruteur te tend l'argument de Basile. Cherche ce qu'il oublie.
:::

:::piege ref=K35 kp=FIN-203.C4:pentification titre="« Retrouvez ce qui s'est passé »"
Dernière question. On te donne la perte ; à toi de remonter jusqu'à la courbe. Ensuite, tu retrouveras le miroir du début.
:::
