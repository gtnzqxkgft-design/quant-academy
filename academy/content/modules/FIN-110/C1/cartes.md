## Le prix où tout se vend {#S1}

:::mission ref=K01 kp=FIN-110.C1:recette retour=S5 titre="La moitié des huîtres a disparu"
Réponds au jugé. La question reviendra à la fin.
:::

:::predire ref=K02 kp=FIN-110.C1:equilibre confiance=oui titre="Quinze euros au lieu de vingt"
Le maire veut que tout le monde puisse s'offrir des huîtres. Il a une idée simple.
--- apres ---
Une étiquette plus basse ne remplit pas le quai. Pour savoir combien il manque, il faut deux règles : celle de ceux qui achètent, celle de ceux qui apportent.
:::

:::carte ref=K03 kp=FIN-110.C1:equilibre lire=def-offre-demande figure=croix titre="Deux règles pour un marché"
La **demande** dit combien les acheteurs veulent de caisses à chaque prix : elle descend. L'**offre** dit combien les producteurs sont prêts à en apporter : elle monte. On note $P$ le prix, $Q$ la quantité. Quand le prix est bloqué, il se vend le plus petit des deux nombres.
:::

:::carte ref=K04 kp=FIN-110.C1:equilibre lire=def-equilibre titre="Le prix où tout se vend"
Au **prix d'équilibre**, les deux quantités sont égales : qui accepte ce prix trouve une caisse, et aucune caisse ne reste. À tout autre prix, quelqu'un est mécontent, et le prix se met à bouger. Dans quel sens ? Regarde qui est mécontent.
:::

:::exemple ref=K05 kp=FIN-110.C1:equilibre pourquoi_apres=3 titre="Trouver ce prix sans tâtonner"
La baie, en milliers de caisses : demande $Q = 100 - 2P$, offre $Q = 4P - 20$.
--- etape but="Écrire que tout se vend" ---
Quantité voulue et quantité apportée sont égales : $100 - 2P = 4P - 20$.
--- etape but="Isoler le prix" ---
$120 = 6P$, donc $P = 20$ €.
--- etape but="Lire la quantité, deux fois" ---
Demande : $100 - 40 = 60$. Offre : $80 - 20 = 60$. Il se vend $60\,000$ caisses.
:::

:::estompe ref=K06 kp=FIN-110.C1:equilibre montrer=1 titre="Où garer cent soixante voitures ?"
Le marché a changé, pas la méthode. Le premier geste est fait.
--- etape but="Écrire que toutes les places se louent" ---
$160 - 8P = 10 + 2P$.
--- etape but="Isoler le prix" ---
$150 = 10P$, donc $P = 15$ €.
--- etape but="Lire la quantité, deux fois" ---
$160 - 120 = 40$ et $10 + 30 = 40$ places.
--- apres ---
Cent soixante conducteurs auraient voulu une place gratuite. Personne n'a fait de liste ni de tirage au sort : c'est le prix qui a trié.
:::

:::pont ref=K07 kp=FIN-110.C1:equilibre domaine=finance titre="La Bourse fait pareil, à la clôture"
Chaque acheteur a son prix, chaque vendeur aussi, et il en faut **un seul**. À la clôture, beaucoup de Bourses rassemblent les ordres et choisissent celui qui fait échanger le plus d'actions. C'est le *fixing*. À toi de le mener.
--- apres ---
Plus le prix monte, moins il y a d'acheteurs et plus il y a de vendeurs : une demande et une offre, en escalier. Le cours de clôture est leur croisement.
:::

## Quelle courbe a bougé ? {#S2}

:::predire ref=K08 kp=FIN-110.C1:choc titre="Pourquoi si cher ?"
Tu reviens dans la baie. Sur le quai, une étiquette neuve.
--- apres ---
Un prix est comme une fièvre : il dit que quelque chose a changé, pas quoi. Commençons par une cause connue, la tempête.
:::

:::manipuler modele=fonction famille=affine ref=K09 kp=FIN-110.C1:choc titre="Provoque la tempête" m=4 p=-20 p_min=-80 p_max=-20 p_pas=6 x=20 x_min=5 x_max=40 x_pas=1 y_min=0 y_max=120 compare=affine compare_m=-2 compare_p=100 nom_a=offre nom_b=demande nom_x="prix" nom_y="milliers de caisses" unite_x=€ sans=racines,formule trace=complet
La tempête retire $30$ à l'offre, à chaque prix : baisse $p$ d'autant. Puis promène le prix jusqu'au croisement.
--- apres ---
Regarde la demande : elle n'a pas bougé. C'est le croisement qui a glissé dessus, vers un prix plus haut et une quantité plus petite. (Beaucoup de manuels échangent les axes : le prix y est à la verticale.)
:::

:::carte ref=K10 kp=FIN-110.C1:choc lire=def-choc figure=glisser-deplacer titre="Glisser, ou se déplacer"
Un **choc** change ce que l'on veut, ou ce que l'on apporte, **à chaque prix** : la courbe se **déplace**. Quand seul le prix du produit change, on **glisse** le long de la courbe. On dit alors *quantité demandée*, et non *demande*.
:::

:::classer ref=K11 kp=FIN-110.C1:choc titre="Qui change d'avis ?"
Pour chaque nouvelle, une seule question : si le prix de la caisse restait le même, qui changerait d'avis ?
--- apres ---
Le prix de l'huître est le seul des cinq qui se lit déjà sur l'axe. Il fait glisser ; les quatre autres déplacent.
:::

:::estompe ref=K12 kp=FIN-110.C1:choc montrer=1 titre="L'enquête : une seule coupable"
Trois relevés, trois mois. Avec le prix seul, tu étais bloqué. Voici les quantités. Le premier relevé est résolu.
--- etape but="Relevé A : 80 milliers de caisses, à 25 €" ---
Offre à $25$ € : $100 - 20 = 80$, elle tient. Demande : $100 - 50 = 50$ prévues, $80$ vendues. La demande a augmenté.
--- etape but="Relevé B : 54 milliers, à 23 €" ---
La demande tient : $100 - 46 = 54$. L'offre prévoyait $72$ : elle a reculé.
--- etape but="Relevé C : 52 milliers, à 18 €" ---
L'offre tient : $72 - 20 = 52$. La demande prévoyait $64$ : elle a reculé.
:::

:::piege ref=K13 kp=FIN-110.C1:choc confiance=oui titre="Le raisonnement qui tourne en rond"
Chaque phrase semble suivre la précédente. Pourtant, avec ce raisonnement, aucun prix ne monterait plus de cinq minutes.
--- apres ---
Un seul mot de travers. « Demande » désigne toute la courbe. Dis « la quantité demandée baisse », et la boucle disparaît.
:::

:::recap refs=K03,P1,K09 titre="Sans regarder"
:::

## Trop cher, ou pas assez ? {#S3}

:::predire ref=K14 kp=FIN-110.C1:elasticite titre="Dix pour cent plus cher"
« Et si la caisse coûtait $10$ % de plus ? », demande la présidente. Avant de calculer, dis-toi un nombre : quelle part des ventes perdrait-on ?
--- apres ---
La même hausse de $10$ % ne fait pas fuir autant de monde selon le prix de départ. Il faut un nombre qui mesure cette sensibilité.
:::

:::carte ref=K15 kp=FIN-110.C1:elasticite lire=def-elasticite titre="La sensibilité, en un nombre"
L'**élasticité-prix**, notée $e$, est la variation de la quantité demandée, en %, quand le prix monte de $1$ %. Sur une droite : $e = \dfrac{P}{Q} \times \text{pente}$. Entre $-1$ et $0$, la demande réagit peu : elle est **inélastique**. Sous $-1$, elle réagit beaucoup : elle est **élastique**.
:::

:::exemple ref=K16 kp=FIN-110.C1:elasticite pourquoi_apres=3 titre="La laverie passe de 4 à 5 €"
Exemple fictif. À $4$ €, une laverie fait $200$ lavages par semaine. À $5$ €, elle n'en fait plus que $170$. Pas de formule de demande : seulement deux relevés.
--- etape but="La hausse du prix, en %" ---
$\dfrac{5 - 4}{4} = +25$ %.
--- etape but="La réaction des clients, en %" ---
$\dfrac{170 - 200}{200} = -15$ %.
--- etape but="La réaction pour 1 % de prix" ---
$e = \dfrac{-15}{25} = -0{,}6$ : pour $1$ % de hausse, $0{,}6$ % de lavages en moins.
:::

:::estompe ref=K17 kp=FIN-110.C1:elasticite montrer=1 titre="Une seule droite, trois réponses"
La demande de la baie perd $2$ milliers de caisses par euro, partout. Son élasticité serait donc la même partout ? Vérifie.
--- etape but="À 10 €" ---
$Q = 80$, donc $e = \dfrac{10}{80} \times (-2) = -0{,}25$.
--- etape but="À 25 €" ---
$Q = 50$, donc $e = \dfrac{25}{50} \times (-2) = -1$.
--- etape but="À 40 €" ---
$Q = 20$, donc $e = \dfrac{40}{20} \times (-2) = -4$.
--- apres ---
Un euro de plus pèse lourd sur un petit prix. Et $2\,000$ caisses perdues pèsent lourd quand il n'en reste que $20\,000$. La pente ne voit ni l'un ni l'autre.
:::

:::predire ref=K18 kp=FIN-110.C1:recette confiance=oui titre="Moins d'inscrits, plus d'argent ?"
Une hausse de prix fait partir des clients, et fait payer plus cher ceux qui restent. Lequel des deux l'emporte ?
--- apres ---
Cela dépend de l'élasticité. Tant que peu de monde s'en va, ceux qui restent compensent. Jusqu'où peut-on monter ?
:::

:::manipuler modele=fonction famille=trinome ref=K19 kp=FIN-110.C1:recette titre="Le prix qui rapporte le plus" a=-2 b=100 c=0 x=8 x_min=0 x_max=50 x_pas=1 y_min=0 y_max=1300 nom_x="prix" nom_y="recette (k€)" unite_x=€ sans=racines,delta masquer=sommet
Voici la recette de la baie, $100P - 2P^2$, en milliers d'euros (k€). Pars de $8$ € et monte. Arrête-toi quand un euro de plus ne rapporte plus rien.
--- apres ---
D'un côté du sommet, monter le prix rapporte. De l'autre, chaque hausse coûte. Il te reste à savoir de quel côté tu es, sans dessiner la courbe.
:::

:::carte ref=K20 kp=FIN-110.C1:recette lire=prop-recette figure=recette-zones titre="De quel côté du sommet ?"
L'élasticité répond. Entre $-1$ et $0$, **monter** un peu le prix augmente la recette : peu de clients s'en vont. Sous $-1$, c'est le **baisser** un peu qui l'augmente : beaucoup de clients arrivent. À $-1$, la recette de la baie est au sommet.
:::

:::estompe ref=K21 kp=FIN-110.C1:recette montrer=1 titre="D'où sort ce −1 ?"
Trois lignes de dérivée suffisent pour le démontrer. La première est faite.
--- etape but="Dériver un produit" ---
$R = P \times Q$ donne $R' = 1 \times Q + P \times Q'$.
--- etape but="Mettre la quantité en facteur" ---
$R' = Q\left(1 + \dfrac{P}{Q}\,Q'\right) = Q(1 + e)$.
--- etape but="Contrôler dans la baie, à 30 €" ---
$40 \times (1 - 1{,}5) = -20$, et $100 - 4 \times 30 = -20$.
--- apres ---
$Q$ est positif : le signe de $R'$ est celui de $1 + e$. Voilà pourquoi tout bascule à $-1$.
:::

:::piege ref=K22 kp=FIN-110.C1:recette confiance=oui titre="La soupe du marché"
Le prix baisse, la file s'allonge, la caisse se remplit plus vite qu'avant. Le vendeur est ravi. Fais ses comptes.
--- apres ---
L'élasticité dit ce qui entre dans la caisse, pas ce qu'il en reste. Pour décider d'un prix, il faudra aussi les coûts : ce sera pour plus loin dans ce module.
:::

:::recap refs=K15,K18,P2 titre="Sans regarder"
:::

## Qui paie la taxe ? {#S4}

:::predire ref=K23 kp=FIN-110.C1:surplus titre="Les euros qui restent en poche"
Tu aurais payé une chose bien plus cher que son prix. Cette différence t'appartient, même si aucun ticket ne la montre. Compte-la pour quatre clients.
--- apres ---
Ajoute tous les clients de la baie, et ces petits gains dessinent un triangle.
:::

:::carte ref=K24 kp=FIN-110.C1:surplus lire=def-surplus figure=surplus titre="Le gain que personne ne voit"
Le **surplus des acheteurs** additionne ce que chacun aurait accepté de payer en plus. C'est le triangle sous la demande, à droite du prix. Le **surplus des vendeurs** additionne ce que chacun reçoit de plus que son minimum : le triangle sous l'offre, à gauche du prix.
:::

:::estompe ref=K25 kp=FIN-110.C1:surplus montrer=1 titre="Et du côté des bateaux ?"
Le triangle des acheteurs est fait. Il te reste celui des producteurs.
--- etape but="Surplus des acheteurs" ---
De $20$ à $50$ €, hauteur $60$ : $\dfrac{(50 - 20) \times 60}{2} = 900$ k€.
--- etape but="Surplus des vendeurs" ---
De $5$ à $20$ € : $\dfrac{(20 - 5) \times 60}{2} = 450$ k€.
--- etape but="Le total" ---
$900 + 450 = 1\,350$ k€ par semaine.
--- apres ---
Un surplus de vendeur n'est pas un profit : le bateau acheté l'an dernier n'y est pas compté. Maintenant, prélevons une taxe là-dessus.
:::

:::predire ref=K26 kp=FIN-110.C1:taxe confiance=oui titre="Une taxe pour réparer le port"
Le maire promet aux familles : « Vous ne paierez rien, ce sont les producteurs qui verseront la taxe. »
--- apres ---
Chaque camp a une porte de sortie : acheter moins, ou récolter moins. Reste à savoir combien paie chacun.
:::

:::manipuler modele=fonction famille=affine ref=K27 kp=FIN-110.C1:taxe titre="Lève la taxe" m=4 p=-20 p_min=-56 p_max=-20 p_pas=12 x=20 x_min=5 x_max=40 x_pas=1 y_min=0 y_max=120 compare=affine compare_m=-2 compare_p=100 nom_a=offre nom_b=demande nom_x="prix payé" nom_y="milliers de caisses" unite_x=€ sans=racines,formule trace=complet
Un cran de $p$, c'est $3$ € de taxe : l'offre perd $3 \times 4 = 12$. Mets $6$ € de taxe, puis promène le prix payé jusqu'au croisement.
--- apres ---
Une taxe agit comme une tempête : l'offre descend, le prix payé monte. Mais le producteur ne garde pas tout ce prix : une part va à la commune.
:::

:::carte ref=K28 kp=FIN-110.C1:taxe lire=prop-partage figure=coin-taxe titre="Celui qui peut le moins s'enfuir"
La taxe $t$ écarte le prix payé du prix gardé. Un euro de plus fait renoncer les acheteurs à $b$ unités ; un euro de moins fait renoncer les vendeurs à $d$ unités. L'acheteur supporte $\dfrac{d}{b + d}$ de la taxe, le vendeur $\dfrac{b}{b + d}$. **Celui qui réagit le moins paie le plus.**
:::

:::estompe ref=K29 kp=FIN-110.C1:taxe montrer=1 titre="Pourquoi ces fractions ?"
Refais le partage à la main, avec une taxe de $9$ €. Le côté des acheteurs est fait.
--- etape but="Les acheteurs renoncent à" ---
$x$ euros de plus, $2$ milliers de caisses par euro : $2x$.
--- etape but="Les producteurs renoncent à" ---
$9 - x$ euros de moins, $4$ milliers par euro : $4(9 - x)$.
--- etape but="Le même nombre de caisses" ---
$2x = 4(9 - x)$, donc $6x = 36$ et $x = 6$ €.
--- apres ---
Remplace $2$ par $b$, $4$ par $d$ et $9$ par $t$ : c'est la démonstration complète. Aucune ligne n'a demandé qui verse la taxe. Est-ce un oubli ?
:::

:::piege ref=K30 kp=FIN-110.C1:taxe confiance=oui titre="Et si c'est l'acheteur qui la verse ?"
« Ce sont les touristes qui paieront ! » Le conseil change le règlement. Les producteurs, soulagés, n'ont plus rien à verser.
--- apres ---
La loi choisit qui fait le chèque. L'offre et la demande décident qui s'appauvrit : c'est l'**incidence** de la taxe. Seule l'étiquette a changé.
:::

:::carte ref=K31 kp=FIN-110.C1:surplus lire=def-perte-seche figure=perte-seche titre="Ce que personne ne récupère"
L'argent de la taxe n'est pas perdu : il passe à l'État ou à la commune. Mais certains échanges n'ont plus lieu, alors qu'ils arrangeaient tout le monde. Ce gain disparu est la **perte sèche** (*deadweight loss* en anglais) : un triangle, avec la taxe pour base et la quantité perdue pour hauteur.
:::

:::recap refs=K24,K28,P4 titre="Sans regarder"
:::

## Comme en entretien {#S5}

:::carte ref=K33 kp=FIN-110.C1:choc titre="Tempête et fêtes, la même semaine"
« Deux chocs en même temps. Que devient le marché ? » On attend d'abord ce dont tu es sûr, puis ce que tu refuses d'affirmer sans calcul.
:::

:::piege ref=K32 kp=FIN-110.C1:recette confiance=oui titre="La seconde tempête"
« Moins d'huîtres, donc des huîtres plus chères : tant mieux pour nous », dit maintenant la présidente. Une nouvelle tempête s'annonce.
--- apres ---
Une bonne règle, appliquée un cran trop loin. L'élasticité change le long de la courbe : vérifie où tu es avant de la réutiliser.
:::

:::carte ref=K34 kp=FIN-110.C1:taxe titre="Deux fois plus de taxe, deux fois plus d'argent ?"
« La taxe rapporte. Doublons-la. » Le budget est déjà imprimé. On te demande de le relire.
:::

:::carte ref=K36 kp=FIN-110.C1:taxe titre="Midi, les caisses sont sur le quai"
« Et si les vendeurs ne peuvent plus réagir du tout ? » La formule n'aide pas celui qui l'a seulement retenue. Raisonne depuis la demande.
:::

:::carte ref=K35 kp=FIN-110.C1:taxe titre="Demain, plus de TVA"
« Sans la TVA, tout baisserait d'autant. » Tu l'entendras un jour à table. Le taux est le vrai ; seul le prix est inventé.
:::

:::piege ref=K37 kp=FIN-110.C1:elasticite confiance=oui titre="« C'est dans mon budget »"
Un patron, un nombre bien mesuré, une multiplication. Il attend ton feu vert.
--- apres ---
Sur le quai, aucun producteur ne choisit le prix : ils sont trop nombreux. La laverie, elle, affiche le sien. Restent trois mystères pour la suite : d'où vient la demande, d'où vient l'offre, et quel prix choisit un vendeur seul ?
:::
