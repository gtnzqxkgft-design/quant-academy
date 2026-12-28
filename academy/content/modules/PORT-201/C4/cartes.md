## Le duel {#S1}

:::mission ref=K01 kp=PORT-201.C4:sharpe retour=S6 titre="Cobalt ou Voile ?"
Des marins-pêcheurs ont mis $40$ M€ en commun pour les mauvais jours. Le trésorier a deux fonds sur la table, et un règlement qu'il n'a pas le droit de dépasser. Tranche au jugé, puis indique ta confiance.
--- apres ---
Comparer deux rendements ne dit rien tant que les risques diffèrent. Ramenés à $6$ % de volatilité, Cobalt donne $4{,}10$ % et Voile $3{,}65$ % : $180\,000$ € d'écart par an. Et le mélange des deux, à trois quarts de Cobalt, donne $4{,}40$ %.
:::

:::predire ref=K02 kp=PORT-201.C4:droite figure=quatre-points titre="Où tombe le mélange ?"
Avec deux titres risqués, un mélange suit une courbe : il gagne en calme. Cette fois, l'un des deux ne bouge pas du tout. Voile à $40$ %, le compte à $60$ %. Choisis un point avant de calculer quoi que ce soit.
--- apres ---
Les deux nombres ont été multipliés par la **même** part : $5{,}5$ points au-dessus de $2$ % deviennent $2{,}2$, et $20$ % de volatilité deviennent $8$ %. Les mélanges avec le compte sont tous sur une ligne droite.
:::

:::exemple ref=K03 kp=PORT-201.C4:droite pourquoi_apres=3 titre="Deux années, et un compte immobile"
Exemple fictif. Pour voir pourquoi rien ne se courbe, réduis Voile à deux années possibles, une chance sur deux : $+27{,}5$ % ou $-12{,}5$ %. Moyenne $7{,}5$ %, écart-type $20$ %. On garde $40$ % de Voile et $60$ % sur un compte à $2$ %.
--- etape but="La bonne année" ---
$0{,}4 \times 27{,}5 + 0{,}6 \times 2 = 12{,}2$ %.
--- etape but="La mauvaise année" ---
$0{,}4 \times (-12{,}5) + 0{,}6 \times 2 = -3{,}8$ %.
--- etape but="La moyenne, puis l'écart à la moyenne" ---
Moyenne : $(12{,}2 - 3{,}8) / 2 = 4{,}2$ %. Les deux années en sont à $8$ points, au-dessus et en dessous.
--- etape but="La règle" ---
$V(aX + b) = a^2\,V(X)$ : la constante $b$ disparaît. La volatilité vaut $0{,}4 \times 20 = 8$ %.
:::

:::carte ref=K04 kp=PORT-201.C4:droite lire=def-sans-risque titre="Sans risque, mais pour qui ?"
Un **actif sans risque** (*risk-free asset*) a un rendement connu d'avance. Ce rendement est le **taux sans risque**, noté $r_f$. Sa **volatilité** (*volatility*), l'écart-type du rendement, est nulle. Tout dépend de deux précisions : pour quelle durée, et dans quelle monnaie ?
:::

:::piege ref=K05 kp=PORT-201.C4:droite confiance=oui titre="Une bonne affaire ?"
Le trésorier fait une découverte au tableur. Il te la montre avec un grand sourire.
--- apres ---
Compte à partir de $2$ %, ce que l'on gagne sans rien risquer. Ce qui dépasse s'appelle le **rendement excédentaire**. Lui et la volatilité baissent ensemble, dans la même proportion. Le compte sert à **doser** le risque, pas à le diversifier.
:::

:::carte ref=K06 kp=PORT-201.C4:droite titre="À toi : règle le robinet"
La part placée dans le fonds s'écrit $y$. Le reste, $1 - y$, va au compte. C'est un robinet : on l'ouvre jusqu'au risque permis, puis on regarde ce qui coule.
:::

:::recap refs=K06,P1 kp=PORT-201.C4:droite titre="Sans regarder"
:::

## Une droite, une pente {#S2}

:::manipuler ref=K07 kp=PORT-201.C4:sharpe modele=fonction famille=affine m=0.35 p=2 x=0 x_min=0 x_max=20 x_pas=1 compare=affine compare_m=0.275 compare_p=2 nom_a="avec Cobalt" nom_b="avec Voile" nom_x="volatilité en %" nom_y="rendement en %" sans=racines,formule titre="Mets-les à égalité"
Les deux droites partent du compte, à $2$ %. Fais avancer la volatilité : à chaque cran, les deux mélanges ont exactement le même risque. Lis les deux rendements espérés quand la volatilité vaut $4$ %.
--- apres ---
Zéro au départ, puis un écart qui grandit à chaque point de risque. Voile promettait plus que Cobalt, et pourtant sa droite est en dessous. Ce qui départage les fonds n'est ni le rendement ni le risque : c'est la **pente**.
:::

:::carte ref=K08 kp=PORT-201.C4:sharpe lire=def-sharpe figure=pente titre="La pente a un nom"
Le **ratio de Sharpe** divise l'**excédent**, les points gagnés au-dessus du taux sans risque, par la volatilité :

$$S = \frac{E(R) - r_f}{\sigma}$$

Cobalt : $3{,}5 / 10 = 0{,}35$. Voile : $5{,}5 / 20 = 0{,}275$. À toi, avec un autre fonds.
:::

:::piege ref=K09 kp=PORT-201.C4:sharpe confiance=oui titre="« Je divise, et voilà »"
Une collègue va plus vite : elle divise le rendement par la volatilité, sans rien retirer. Le classement a l'air propre.
--- apres ---
Avec son calcul, le compte lui-même aurait un score infini : $2$ % divisés par zéro. Oublier $r_f$, c'est féliciter un fonds pour l'argent que le compte donnait déjà.
:::

:::carte ref=K10 kp=PORT-201.C4:sharpe titre="Remets la preuve debout"
Tu as vu une droite. Il reste à montrer que c'en est une, pour n'importe quel fonds $A$. L'idée tient en un mot : faire disparaître $y$. Les cinq lignes sont là, en désordre.
--- apres ---
La forme est celle de $y = mx + p$ : l'ordonnée à l'origine est $r_f$, la pente est le ratio de Sharpe. Un fonds, un compte, une droite.
:::

:::predire ref=K11 kp=PORT-201.C4:levier titre="Neuf pour cent, sinon rien"
La mutuelle d'à côté a un règlement plus souple. Son président veut $9$ % en moyenne, et il ne veut entendre parler que de Cobalt, qui en rapporte $5{,}5$. Tout le monde lève les yeux au ciel. Et toi ?
--- apres ---
Rien n'oblige le robinet à s'arrêter à $100$ %. En empruntant à $2$ % autant que l'on possède, on reçoit $2 \times 5{,}5 - 2 = 9$ %. La volatilité double elle aussi : $20$ %.
:::

:::carte ref=K12 kp=PORT-201.C4:levier lire=def-levier titre="Au-delà de cent pour cent"
Une part $y$ plus grande que $1$ : on **emprunte** pour placer plus que son capital. C'est l'**effet de levier** (*leverage*). Tout se rapporte à son **propre** argent : le rendement espéré vaut toujours $r_f + y\,(E(R) - r_f)$, et la volatilité $y\,\sigma$.
:::

:::manipuler ref=K13 kp=PORT-201.C4:levier modele=fonction famille=affine m=0.15 p=4 x=10 x_min=10 x_max=24 x_pas=1 compare=affine compare_m=0.275 compare_p=2 nom_a="Cobalt à crédit" nom_b="avec Voile" nom_x="volatilité en %" nom_y="rendement en %" sans=racines,formule titre="La banque se sert"
En vrai, un emprunt coûte plus cher qu'un compte ne rapporte. Ici, $4$ % contre $2$ %. Au-delà de $10$ % de volatilité, il faut emprunter pour avoir plus de Cobalt. Voile, lui, va jusqu'à $20$ % sans dette. Avance et surveille les deux droites.
--- apres ---
Le duel change de gagnant. Chaque euro emprunté ne laisse plus que $5{,}5 - 4 = 1{,}5$ point : la droite de Cobalt s'aplatit. Le meilleur ratio gagne partout seulement si l'on emprunte au taux auquel on prête.
:::

:::piege ref=K14 kp=PORT-201.C4:levier titre="La même baisse, deux fois"
Le président au grand appétit a signé son emprunt. L'année tourne mal. Il se rassure : « Cobalt n'a perdu que $12$ %, ce n'est pas la mer à boire. »
--- apres ---
La baisse compte double, et la banque veut quand même ses intérêts. À $-48$ %, il ne lui resterait rien : $2 \times 48 + 4 = 100$. Sans emprunt, il aurait encore plus de la moitié de son argent.
:::

:::recap refs=K12,P2 titre="Sans regarder"
:::

## La droite la plus raide {#S3}

:::predire ref=K15 kp=PORT-201.C4:tangent confiance=oui titre="Faire entrer le perdant"
Cobalt a gagné le duel : $0{,}35$ contre $0{,}275$. Une stagiaire propose de remettre du Voile dans le panier. Autour de la table, on sourit : pourquoi mélanger le premier avec le dernier ?
--- apres ---
Un fonds se juge avec ses voisins, pas tout seul. Voile est moins bon que Cobalt, mais il ne tombe pas les mêmes jours..
:::

:::exemple ref=K16 kp=PORT-201.C4:tangent pourquoi_apres=3 titre="Moitié-moitié, en trois lignes"
Exemple fictif. Cobalt : excédent $3{,}5$ %, volatilité $10$ %. Voile : excédent $5{,}5$ %, volatilité $20$ %. Corrélation $0{,}25$, donc covariance $0{,}25 \times 0{,}1 \times 0{,}2 = 0{,}005$. On en prend la moitié de chaque.
--- etape but="L'excédent : une moyenne" ---
$0{,}5 \times 3{,}5 + 0{,}5 \times 5{,}5 = 4{,}5$ %.
--- etape but="La variance : les deux carrés, et la covariance deux fois" ---
$0{,}25 \times 0{,}01 + 0{,}25 \times 0{,}04 + 2 \times 0{,}25 \times 0{,}005 = 0{,}015$.
--- etape but="La volatilité, puis la pente" ---
$\sqrt{0{,}015} \approx 0{,}1225$, soit $12{,}25$ %. Pente : $4{,}5 / 12{,}25 \approx 0{,}37$.
:::

:::manipuler ref=K17 kp=PORT-201.C4:tangent modele=secante f="(3.5*x + 5.5*(1-x))/racine(100*x^2 + 400*(1-x)^2 + 100*x*(1-x))" a=0.2 a_min=0 a_max=1 a_pas=0.05 h=0.01 h_crans=-0.01,0.01 x_min=-0.05 x_max=1.05 y_min=0.2 y_max=0.45 sans=formule,derivee nom_x="part de Cobalt" nom_y="ratio de Sharpe" titre="Cherche le sommet"
À gauche, tout Voile. À droite, tout Cobalt. Entre les deux, chaque dosage a sa pente. Déplace $a$, la part de Cobalt : $f(a)$ est le ratio de Sharpe du mélange. Arrête-toi au plus haut. Au sommet, le taux d'accroissement change de signe.
--- apres ---
Regarde comme le sommet est plat : cinq points de trop ou de moins, et la pente passe de $0{,}400$ à $0{,}398$. Un bon dosage approximatif vaut presque le meilleur. Heureusement, car les prévisions ne sont jamais exactes.
:::

:::pont ref=K18 kp=PORT-201.C4:tangent domaine=physique figure=trois-sommets titre="Vu du pont"
En mer, un rayon laser part de l'œil d'un marin, à l'horizontale, puis se relève doucement. Il bute sur un sommet, puis sur un autre, et finit par passer au-dessus de tout. Le même calcul choisit un portefeuille.
--- apres ---
La hauteur de l'œil joue le rôle du taux sans risque, la distance celui de la volatilité. Le sommet qui cache le ciel n'est ni le plus haut ni le plus proche : c'est celui de plus grande pente, **mesurée depuis l'œil**.
:::

:::carte ref=K19 kp=PORT-201.C4:tangent lire=def-tangent figure=droite-tangente titre="Le portefeuille tangent"
Le mélange de plus grand ratio de Sharpe s'appelle le **portefeuille tangent** (*tangency portfolio*), noté $T$. Sa droite touche la **frontière efficiente** (*efficient frontier*), la courbe des meilleurs mélanges, sans la couper. Une droite plus raide ne toucherait plus aucun mélange.
:::

:::piege ref=K20 kp=PORT-201.C4:tangent confiance=oui titre="Le plus calme, évidemment"
Le mélange le moins agité de tous contient $87{,}5$ % de Cobalt. Le trésorier est prudent, son règlement aussi. Son choix est vite fait.
--- apres ---
Être prudent, c'est prendre peu de volatilité **au total**. Le compte s'en charge. Le panier, lui, doit rapporter le plus possible pour chaque point de risque. Ce sont deux réglages différents.
:::

## La preuve par la goutte {#S4}

:::predire ref=K21 kp=PORT-201.C4:test-tangent titre="Une goutte de Voile"
On ne va pas essayer tous les dosages du monde. On va en changer un, d'une goutte, et regarder si la pente bouge. Départ : tout en Cobalt, dont chaque point de volatilité rapporte $0{,}35$ point.
--- apres ---
Cette goutte est payée trois fois mieux que le reste. Pourquoi ? Voile suit peu Cobalt : une goutte ajoute de l'excédent, et presque pas de volatilité. Tant qu'une goutte est mieux payée que la pente, on en remet.
:::

:::estompe ref=K22 kp=PORT-201.C4:test-tangent montrer=1 parties=b,c titre="Interroge chaque fonds"
Le calcul de la goutte cachait une clé : ce qu'un titre ajoute au risque dépend de sa **covariance avec le portefeuille**. Le produit $\Sigma w$ donne ces covariances. Départ, cette fois : moitié-moitié. Quel fonds rapporte le plus d'excédent par unité de covariance ?
--- etape but="Les covariances avec le mélange moitié-moitié" ---
Cobalt : $0{,}5 \times 0{,}01 + 0{,}5 \times 0{,}005 = 0{,}0075$. Voile : $0{,}5 \times 0{,}005 + 0{,}5 \times 0{,}04 = 0{,}0225$.
--- etape but="Cobalt : excédent par unité de covariance" ---
$0{,}035 / 0{,}0075 \approx 4{,}67$.
--- etape but="Voile : la même question" ---
$0{,}055 / 0{,}0225 \approx 2{,}44$. Cobalt est bien mieux payé : il en faut davantage. Et à $75$ % de Cobalt, $25$ % de Voile, les deux rapports valent $4$.
:::

:::carte ref=K23 kp=PORT-201.C4:test-tangent lire=prop-test titre="Le test du tangent"
Au portefeuille tangent, chaque titre a le même rapport $\dfrac{E(R_i) - r_f}{\mathrm{Cov}(R_i, R_T)}$. Si l'un des rapports est plus grand, ce titre est trop peu présent : une goutte de plus améliorerait la pente. Quand ils sont tous égaux, il n'y a plus rien à gagner.
:::

:::carte ref=K24 kp=PORT-201.C4:test-tangent titre="Pourquoi le test ne ment pas"
Pour prouver qu'on est au sommet, on suppose qu'on peut encore monter, et on tombe sur une absurdité. Remets les cinq phrases dans l'ordre. ($S_T$ : le ratio de Sharpe de $T$.)
--- apres ---
Une dose $h$ ajoute $h\,(E(R_i) - r_f)$ d'excédent et environ $h\,\mathrm{Cov}(R_i, R_T) / \sigma_T$ de volatilité. Leur quotient vaut $S_T$, ce qui s'écrit aussi :

$$E(R_i) - r_f = \frac{\mathrm{Cov}(R_i, R_T)}{\sigma_T^2}\,(E(R_T) - r_f)$$

Cette ligne sera la vedette d'un prochain chapitre.
:::

:::carte ref=K25 kp=PORT-201.C4:tangent lire=def-methode titre="Le sommet, sans tâtonner"
Au tangent, les covariances $\Sigma w$ sont proportionnelles aux excédents. On résout donc $\Sigma z = $ excédents, puis on divise par $z_1 + z_2$. Pour Cobalt et Voile (lignes multipliées par $1\,000$) : $10z_1 + 5z_2 = 35$ et $5z_1 + 40z_2 = 55$. D'où $z = (3\,; 1)$ : $75$ % et $25$ %. À toi, avec deux autres fonds.
:::

:::recap refs=K19,K23,P5 titre="Sans regarder"
:::

## Tout le monde, le même panier {#S5}

:::predire ref=K26 kp=PORT-201.C4:separation confiance=oui titre="Trois sociétaires, trois caractères"
La mutuelle propose maintenant un placement à chacun de ses membres. Une veuve très prudente, un couple sans histoires, un jeune patron qui n'a peur de rien. Le conseiller sort déjà trois brochures.
--- apres ---
Deux droites parties du même point ne se recroisent pas : la plus raide est au-dessus à $3$ % de volatilité comme à $20$ %. Le meilleur panier est donc le même pour tous. Chacun tourne ensuite son robinet.
:::

:::estompe ref=K27 kp=PORT-201.C4:separation montrer=1 parties=b,c titre="Les quarante millions"
Le trésorier a son panier : trois quarts de Cobalt, un quart de Voile, $6$ % espérés, $10$ % de volatilité. Il a aussi son règlement : $6$ % de volatilité pour l'ensemble. Il ne reste qu'à écrire les virements.
--- etape but="Le robinet" ---
$y = 6 / 10 = 0{,}6$, soit $0{,}6 \times 40 = 24$ M€ dans le panier et $16$ M€ au compte.
--- etape but="Le virement vers Cobalt" ---
$0{,}75 \times 24 = 18$ M€. Il reste $6$ M€ pour Voile.
--- etape but="Ce que la mutuelle peut espérer" ---
$2 + 0{,}6 \times (6 - 2) = 4{,}4$ %, soit $1{,}76$ M€ par an en moyenne. Aucun des deux fonds, seul, n'en donnait autant à ce risque.
:::

:::carte ref=K28 kp=PORT-201.C4:separation lire=prop-separation figure=droite-de-marche titre="Deux fonds suffisent"
Le goût du risque ne règle que la part $y$. Le panier reste $T$ : c'est la **séparation** en deux fonds (*two-fund separation*). Tout le monde se promène sur une seule ligne, la **droite de marché des capitaux** (*capital market line*) : $E = r_f + S_T\,\sigma$.
:::

:::classer ref=K29 kp=PORT-201.C4:separation titre="Robinet ou recette ?"
Cinq nouvelles tombent sur le bureau du trésorier. Pour chacune, une seule question : refaire le dosage Cobalt-Voile, tourner simplement le robinet, ou ne rien changer ?
--- apres ---
Une nouvelle sur **toi** tourne le robinet. Une nouvelle sur **les placements** change la recette, taux sans risque compris. Et si tout le monde faisait ce calcul, avec les mêmes prévisions ? Tout le monde voudrait le même panier. Un prochain chapitre part de là.
:::

:::pont ref=K30 kp=PORT-201.C4:sharpe domaine=finance titre="Pour de vrai : une année américaine"
Le fonds SPY suit cinq cents grandes sociétés américaines. Les deux premiers nombres de la question sont réels. Le troisième, le taux sans risque, est supposé.
--- apres ---
Un bon bulletin, pour une seule année et calculé après coup. Une autre année aurait donné un tout autre nombre, parfois négatif. Un ratio de Sharpe est une estimation : demande toujours sur combien d'années.
:::

:::carte ref=K31 kp=PORT-201.C4:separation titre="Les petits caractères"
« Tout le monde, le même panier » : la phrase est belle, et elle a des conditions. Un bon financier les connaît mieux que la phrase. Trouve celles que le calcul a utilisées sans le dire.
--- apres ---
Emprunter coûte plus cher que prêter. Les moyennes et les corrélations sont devinées, jamais connues. Et la volatilité voit mal les catastrophes rares. Le modèle reste utile : il dit quoi vérifier.
:::

:::travail duree=20 titre="Le bulletin d'un vrai fonds"
Choisis un fonds ou un ETF. Sur sa fiche ou son rapport, trouve sa performance annualisée et sa volatilité, sur la **même** durée. Prends un taux sans risque crédible, et calcule son ratio de Sharpe.
--- grille ---
- J'ai noté le fonds, la durée et la monnaie.
- La performance et la volatilité portent sur la même période.
- J'ai écrit d'où vient mon taux sans risque.
- J'ai comparé avec un second fonds, sur la même durée.
- J'ai écrit une chose que ce nombre ne montre pas.
--- apres ---
Deux fonds, un même calcul, une limite nommée : tu as de quoi tenir deux minutes en entretien sur un exemple réel.
:::

## Comme en entretien {#S6}

:::carte ref=K32 kp=PORT-201.C4:levier titre="À toi : le client pressé"
Le client a déjà fait son choix : « Il me faut douze pour cent, donc je prends le fonds à douze pour cent. » Le recruteur te regarde. Tu as le droit de proposer autre chose.
:::

:::carte ref=K33 kp=PORT-201.C4:sharpe titre="À toi : de mois en année"
Le recruteur griffonne un nombre et retourne la feuille. Question courte, réponse courte, et une hypothèse à ne pas oublier.
:::

:::carte ref=K34 kp=PORT-201.C4:tangent titre="À toi : deux stratégies sans lien"
Aucune volatilité n'est donnée. Beaucoup de candidats s'arrêtent là. Il existe pourtant une figure de collège dans cette question.
:::

:::carte ref=K35 kp=PORT-201.C4:test-tangent titre="À toi : faut-il refuser le mauvais élève ?"
On te propose un fonds quatre fois moins bon que ton portefeuille. Le réflexe est de refuser. Pense à la goutte.
:::

:::piege ref=K36 kp=PORT-201.C4:sharpe confiance=oui titre="Trente-cinq mois sans une vague"
Ce fonds assure des bateaux contre les tempêtes. Il encaisse un peu chaque mois. Le recruteur montre deux nombres, calculés à un mois d'intervalle.
:::
